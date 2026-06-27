#!/usr/bin/env python3
"""Generate Wedof SDK resource modules and client from OpenAPI spec."""

from __future__ import annotations

import json
import keyword
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SPEC_PATH = ROOT / "docs" / "wedof-openapi.json"
CATALOG_PATH = ROOT / "docs" / "wedof-endpoints.json"
SRC = ROOT / "src" / "wedof_sdk"
RESOURCES_DIR = SRC / "resources"


def to_snake(name: str) -> str:
    """Convert camelCase/PascalCase/kebab-case to snake_case."""
    name = name.replace("-", "_")
    # Insert underscores between lowercase/digit and uppercase
    name = re.sub(r"(?<=[a-z0-9])(?=[A-Z])", "_", name)
    # Handle consecutive acronyms: JSONFoo -> json_foo
    name = re.sub(r"(?<=[A-Z])(?=[A-Z][a-z])", "_", name)
    return name.lower()


def safe_identifier(name: str) -> str:
    """Make a valid Python identifier, avoiding keywords."""
    name = to_snake(name)
    if keyword.iskeyword(name):
        return name + "_"
    return name


def pascal_case(name: str) -> str:
    return "".join(part.capitalize() for part in name.split("_"))


def schema_type_hint(schema: dict[str, Any]) -> str:
    t = schema.get("type")
    if t == "string":
        return "str"
    if t == "integer":
        return "int"
    if t == "number":
        return "float"
    if t == "boolean":
        return "bool"
    if t == "array":
        items = schema.get("items", {})
        return f"list[{schema_type_hint(items)}]"
    return "Any"


def load_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def build_method(op: dict[str, Any], path: str, method: str) -> tuple[str, str]:
    params = op.get("parameters", [])
    path_params: list[dict[str, Any]] = []
    query_params: list[dict[str, Any]] = []
    for p in params:
        if p.get("in") == "path":
            path_params.append(p)
        elif p.get("in") == "query":
            query_params.append(p)

    has_body = "requestBody" in op

    # Method name from operationId, sanitized.
    op_id = op.get("operationId", f"{method}_{path}")
    method_name = safe_identifier(op_id)

    arg_defs: list[str] = []
    path_args: list[tuple[str, str]] = []
    for p in path_params:
        py_name = safe_identifier(p["name"])
        hint = schema_type_hint(p.get("schema", {}))
        arg_defs.append(f"{py_name}: {hint}")
        path_args.append((p["name"], py_name))

    query_arg_map: list[tuple[str, str]] = []  # original -> python
    for p in query_params:
        py_name = safe_identifier(p["name"])
        hint = schema_type_hint(p.get("schema", {}))
        arg_defs.append(f"{py_name}: {hint} | None = None")
        query_arg_map.append((p["name"], py_name))

    if has_body:
        arg_defs.append("body: Any = None")

    arg_defs.append("**kwargs: Any")

    signature = f"def {method_name}(self, {', '.join(arg_defs)}) -> Any:"

    # Docstring
    summary = op.get("summary", "")
    desc = op.get("description", "")
    doc_lines = [summary] if summary else []
    if desc and desc != summary:
        doc_lines.append("")
        doc_lines.extend(desc.splitlines())
    doc_lines.append("")
    doc_lines.append(f"Endpoint: ``{method.upper()} {path}``")
    docstring = '\n        """' + "\n        ".join(doc_lines) + '\n        """'

    # Build URL with path params formatted
    url_expr = repr(path)
    if path_args:
        # Use .format(**{...})
        format_kwargs = ", ".join(f"{repr(orig)}: {py}" for orig, py in path_args)
        url_expr = f"{repr(path)}.format(**{{{format_kwargs}}})"

    # Build params dict
    query_items = ", ".join(f"{repr(orig)}: {py}" for orig, py in query_arg_map)
    params_expr = (
        f"{{k: v for k, v in {{{query_items}}}.items() if v is not None}}"
        if query_arg_map
        else "{}"
    )

    if has_body:
        call = (
            f"return self._client._request(\n"
            f"            method={repr(method.upper())},\n"
            f"            url={url_expr},\n"
            f"            params={params_expr},\n"
            f"            json=body,\n"
            f"            **kwargs,\n"
            f"        )"
        )
    else:
        call = (
            f"return self._client._request(\n"
            f"            method={repr(method.upper())},\n"
            f"            url={url_expr},\n"
            f"            params={params_expr},\n"
            f"            **kwargs,\n"
            f"        )"
        )

    source = f"""    {signature}{docstring}
        {call}
"""
    return method_name, source


def generate_resources(spec: dict[str, Any], catalog: dict[str, Any]) -> dict[str, dict[str, Any]]:
    resources: dict[str, dict[str, Any]] = {}
    for group in catalog["groups"]:
        first_path = group["endpoints"][0]["path"]
        segment = first_path.split("/")[2]
        module_name = to_snake(segment)
        class_name = pascal_case(module_name) + "Resource"
        methods: list[tuple[str, str]] = []
        for ep in group["endpoints"]:
            path = ep["path"]
            method = ep["method"].lower()
            op = spec["paths"][path][method]
            methods.append(build_method(op, path, method))
        resources[module_name] = {
            "class_name": class_name,
            "module_name": module_name,
            "methods": methods,
        }
    return resources


def write_resource_module(
    module_name: str, class_name: str, methods: list[tuple[str, str]]
) -> None:
    RESOURCES_DIR.mkdir(parents=True, exist_ok=True)
    lines = [
        "from __future__ import annotations",
        "",
        "from typing import Any, TYPE_CHECKING",
        "",
        "if TYPE_CHECKING:",
        "    from ..client import WedofClient",
        "",
        "",
        f"class {class_name}:",
        "    def __init__(self, client: WedofClient) -> None:",
        "        self._client = client",
        "",
    ]
    for _method_name, method_src in methods:
        lines.extend(method_src.rstrip().splitlines())
        lines.append("")
    (RESOURCES_DIR / f"{module_name}.py").write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_resources_init(resources: dict[str, dict[str, Any]]) -> None:
    lines = ["from __future__ import annotations", ""]
    for module_name, info in sorted(resources.items()):
        lines.append(f"from .{module_name} import {info['class_name']}")
    lines.append("")
    all_list = [info["class_name"] for info in resources.values()]
    lines.append(f"__all__ = {sorted(all_list)!r}")
    lines.append("")
    (RESOURCES_DIR / "__init__.py").write_text("\n".join(lines), encoding="utf-8")


def write_client(resources: dict[str, dict[str, Any]]) -> None:
    import_lines = [
        f"from .resources.{module_name} import {info['class_name']}"
        for module_name, info in sorted(resources.items())
    ]
    init_lines = [
        f"        self.{module_name} = {info['class_name']}(self)"
        for module_name, info in sorted(resources.items())
    ]

    source = f'''from __future__ import annotations

from collections.abc import Callable, Iterator
from typing import Any

import httpx

{chr(10).join(import_lines)}


class WedofClient:
    """Client for the Wedof / CertiPlace API."""

    def __init__(
        self,
        api_key: str,
        *,
        base_url: str = "https://www.wedof.fr",
        timeout: float = 30.0,
        httpx_client: httpx.Client | None = None,
    ) -> None:
        self._api_key = api_key
        self._base_url = base_url.rstrip("/")
        headers = {{
            "X-API-KEY": api_key,
            "Accept": "application/json",
            "Content-Type": "application/json",
        }}
        self._client = httpx_client or httpx.Client(
            headers=headers, timeout=timeout, base_url=self._base_url
        )
{chr(10).join(init_lines)}

    def _request(
        self,
        method: str,
        url: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any = None,
        **kwargs: Any,
    ) -> Any:
        response = self._client.request(method, url, params=params, json=json, **kwargs)
        response.raise_for_status()
        if response.status_code == 204 or not response.content:
            return None
        return response.json()

    def paginate(
        self,
        method: Callable[..., Any],
        *,
        limit: int = 100,
        **kwargs: Any,
    ) -> Iterator[Any]:
        """Iterate through all pages of a ``limit``/``page``-paginated endpoint.

        Example::

            for folder in client.paginate(client.registration_folders.get_app_api_registrationfolder_list):
                print(folder["externalId"])
        """
        page = 1
        while True:
            response = method(limit=str(limit), page=str(page), **kwargs)
            items = response
            if isinstance(response, dict):
                items = response.get("items") or response.get("data") or []
            if not isinstance(items, list):
                items = []
            yield from items
            if len(items) < limit:
                break
            page += 1

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> WedofClient:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()
'''
    (SRC / "client.py").write_text(source, encoding="utf-8")


def write_package_init(resources: dict[str, dict[str, Any]]) -> None:
    lines = [
        "from __future__ import annotations",
        "",
        "from .client import WedofClient",
        "",
        '__all__ = ["WedofClient"]',
        "",
    ]
    (SRC / "__init__.py").write_text("\n".join(lines), encoding="utf-8")


def main() -> None:
    spec = load_json(SPEC_PATH)
    catalog = load_json(CATALOG_PATH)
    resources = generate_resources(spec, catalog)
    for module_name, info in resources.items():
        write_resource_module(module_name, info["class_name"], info["methods"])
    write_resources_init(resources)
    write_client(resources)
    write_package_init(resources)
    print(f"Generated {len(resources)} resource modules and client.")


if __name__ == "__main__":
    main()
