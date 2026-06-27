from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class SessionsResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_session_show(self, id: str, external_id: str, **kwargs: Any) -> Any:
        """Récupérer une session

        Récupérer une session par son ID. Via OAuth2, cet appel nécessite le scope 'session:read'.

        Endpoint: ``GET /api/sessions/{externalId}``
        """
        return self._client._request(
            method="GET",
            url="/api/sessions/{externalId}".format(**{"id": id, "externalId": external_id}),
            params={},
            **kwargs,
        )

    def get_app_api_session_list(
        self,
        order: Any | None = None,
        siret: str | None = None,
        certif_info: str | None = None,
        training_id: str | None = None,
        training_action_id: str | None = None,
        since: str | None = None,
        until: str | None = None,
        query: str | None = None,
        sort: str | None = None,
        limit: str | None = None,
        state: str | None = None,
        recruitment_status: str | None = None,
        eligible: str | None = None,
        page: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister toutes les sessions de l'organisme de l'utilisateur courant. Peut aussi lister les actions de formation de manière filtrée

        Récupère l'ensemble des sessions liées à l'organisme de l'utilisateur connecté. NOTA : les paramètres sont cumulatifs et deux paramètres incompatibles renverront un résultat vide. Via OAuth2, cet appel nécessite le scope 'session:read'.

        Endpoint: ``GET /api/sessions``
        """
        return self._client._request(
            method="GET",
            url="/api/sessions",
            params={
                k: v
                for k, v in {
                    "order": order,
                    "siret": siret,
                    "certifInfo": certif_info,
                    "trainingId": training_id,
                    "trainingActionId": training_action_id,
                    "since": since,
                    "until": until,
                    "query": query,
                    "sort": sort,
                    "limit": limit,
                    "state": state,
                    "recruitmentStatus": recruitment_status,
                    "eligible": eligible,
                    "page": page,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_session_create(self, body: Any = None, **kwargs: Any) -> Any:
        """Créer une session (BETA)

        Créer une session, dans un premier temps uniquement dans le catalogue interne Wedof. Via OAuth2, cet appel nécessite le scope 'session:write'

        Endpoint: ``POST /api/sessions``
        """
        return self._client._request(
            method="POST",
            url="/api/sessions",
            params={},
            json=body,
            **kwargs,
        )

    def delete_app_api_session_delete(self, id: str, **kwargs: Any) -> Any:
        """Supprimer une session de formation (BETA)

        Supprime une session de formation par son ID, dans un premier temps uniquement dans le catalogue interne Wedof. Via OAuth2, cet appel nécessite le scope 'session:write'.

        Endpoint: ``DELETE /api/sessions/{id}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/sessions/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )
