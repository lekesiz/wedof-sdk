from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class CertificationPartnerAuditTemplatesResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_certificationpartneraudittemplate_show(self, id: str, **kwargs: Any) -> Any:
        """Récupérer un modèle d'audit

        Récupérer un modèle d'audit par son id.

        Endpoint: ``GET /api/certificationPartnerAuditTemplates/{id}``
        """
        return self._client._request(
            method="GET",
            url="/api/certificationPartnerAuditTemplates/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def delete_app_api_certificationpartneraudittemplate_delete(
        self, id: str, **kwargs: Any
    ) -> Any:
        """Supprimer un modèle d'audit

        Supprimer un modèle d'audit via son id.

        Endpoint: ``DELETE /api/certificationPartnerAuditTemplates/{id}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/certificationPartnerAuditTemplates/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def get_app_api_certificationpartneraudittemplate_list(
        self,
        certif_info: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister les modèles d'audit selon le critère certifInfo

        Récupère les modèles d'audit en fonction du certifInfo.

        Endpoint: ``GET /api/certificationPartnerAuditTemplates``
        """
        return self._client._request(
            method="GET",
            url="/api/certificationPartnerAuditTemplates",
            params={
                k: v
                for k, v in {"certifInfo": certif_info, "limit": limit, "page": page}.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_certificationpartneraudittemplate_duplicate(
        self, id: str, **kwargs: Any
    ) -> Any:
        """Dupliquer un modèle d'audit

        Dupliquer un modèle d'audit.

        Endpoint: ``POST /api/certificationPartnerAuditTemplates/duplicateTemplate/{id}``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationPartnerAuditTemplates/duplicateTemplate/{id}".format(
                **{"id": id}
            ),
            params={},
            **kwargs,
        )
