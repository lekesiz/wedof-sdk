from __future__ import annotations

from typing import Any

import httpx
import pytest
import respx

from wedof_sdk import WedofClient


@pytest.fixture
def client() -> WedofClient:
    return WedofClient(api_key="test-key")


def test_client_headers(client: WedofClient) -> None:
    assert client._client.headers["X-API-KEY"] == "test-key"
    assert client._client.headers["Accept"] == "application/json"


def test_client_context_manager() -> None:
    with WedofClient(api_key="t") as c:
        assert c._api_key == "t"


@respx.mock
def test_get_attendee(client: WedofClient) -> None:
    route = respx.get("https://www.wedof.fr/api/attendees/123").respond(
        200, json={"id": 123, "lastName": "Doe"}
    )
    result = client.attendees.get_show_attendee_by_id(id="123")
    assert result["lastName"] == "Doe"
    assert route.called


@respx.mock
def test_list_certification_folders(client: WedofClient) -> None:
    route = respx.get("https://www.wedof.fr/api/certificationFolders").respond(
        200,
        json=[{"externalId": "cf-1", "state": "created"}],
    )
    result = client.certification_folders.get_list(limit="10", siret="all")
    assert result[0]["externalId"] == "cf-1"
    assert route.called
    request = route.calls.last.request
    assert request.url.params["limit"] == "10"
    assert request.url.params["siret"] == "all"


@respx.mock
def test_create_activity(client: WedofClient) -> None:
    payload = {"title": "Follow-up", "type": "phone"}
    route = respx.post(
        "https://www.wedof.fr/api/activities/RegistrationFolder/RF-1"
    ).respond(201, json={"id": "act-1", "title": "Follow-up"})
    result = client.activities.post_app_api_activity_create(
        entity_class="RegistrationFolder",
        entity_id="RF-1",
        body=payload,
    )
    assert result["id"] == "act-1"
    assert route.called
    assert (
        route.calls.last.request.content
        == httpx.Request("POST", "http://x", json=payload).content
    )


@respx.mock
def test_update_attendee(client: WedofClient) -> None:
    payload = {"lastName": "Updated"}
    route = respx.put("https://www.wedof.fr/api/attendees/123").respond(
        200, json={"id": 123, "lastName": "Updated"}
    )
    result = client.attendees.put_app_api_attendee_update(id="123", body=payload)
    assert result["lastName"] == "Updated"
    assert route.called


@respx.mock
def test_delete_activity(client: WedofClient) -> None:
    route = respx.delete("https://www.wedof.fr/api/activities/abc").respond(204)
    result = client.activities.delete_app_api_activity_delete(id="abc")
    assert result is None
    assert route.called


@respx.mock
def test_http_error(client: WedofClient) -> None:
    respx.get("https://www.wedof.fr/api/attendees/123").respond(403, json={"error": "forbidden"})
    with pytest.raises(httpx.HTTPStatusError):
        client.attendees.get_show_attendee_by_id(id="123")


def test_paginate_array(client: WedofClient) -> None:
    call_count = 0
    responses: list[list[dict[str, Any]]] = [
        [{"id": "1"}, {"id": "2"}],
        [{"id": "3"}],
    ]

    def fake_method(*, limit: str | None = None, page: str | None = None, **kwargs: Any) -> Any:
        nonlocal call_count
        resp = responses[call_count]
        call_count += 1
        return resp

    items = list(client.paginate(fake_method, limit=2))
    assert [i["id"] for i in items] == ["1", "2", "3"]
    assert call_count == 2


def test_paginate_dict(client: WedofClient) -> None:
    call_count = 0
    responses: list[dict[str, Any]] = [
        {"items": [{"id": "1"}], "page": 1},
        {"items": [{"id": "2"}], "page": 2},
        {"items": [], "page": 3},
    ]

    def fake_method(*, limit: str | None = None, page: str | None = None, **kwargs: Any) -> Any:
        nonlocal call_count
        resp = responses[call_count]
        call_count += 1
        return resp

    items = list(client.paginate(fake_method, limit=1))
    assert [i["id"] for i in items] == ["1", "2"]
    assert call_count == 3
