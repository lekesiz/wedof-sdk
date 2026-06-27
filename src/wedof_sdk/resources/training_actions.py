from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class TrainingActionsResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_trainingaction_show(
        self, external_id: str, data_provider: str, **kwargs: Any
    ) -> Any:
        """Récupérer une action de formation

        Récupérer une action de formation par son ID. Via OAuth2, cet appel nécessite le scope 'trainingaction:read'.

        Endpoint: ``GET /api/trainingActions/{externalId}/{dataProvider}``
        """
        return self._client._request(
            method="GET",
            url="/api/trainingActions/{externalId}/{dataProvider}".format(
                **{"externalId": external_id, "dataProvider": data_provider}
            ),
            params={},
            **kwargs,
        )

    def get_app_api_trainingaction_show_1(self, external_id: str, **kwargs: Any) -> Any:
        """Récupérer une action de formation

        Récupérer une action de formation par son ID. Via OAuth2, cet appel nécessite le scope 'trainingaction:read'.

        Endpoint: ``GET /api/trainingActions/{externalId}``
        """
        return self._client._request(
            method="GET",
            url="/api/trainingActions/{externalId}".format(**{"externalId": external_id}),
            params={},
            **kwargs,
        )

    def get_app_api_trainingaction_list(
        self,
        order: Any | None = None,
        proposal_code: str | None = None,
        proposal_id: str | None = None,
        certif_info: str | None = None,
        siret: str | None = None,
        training_id: str | None = None,
        state: str | None = None,
        eligible: str | None = None,
        query: str | None = None,
        data_provider: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister toutes les actions de formation de l'organisme de l'utilisateur courant. Peut aussi lister les actions de formation de manière filtrée

        Récupère l'ensemble des actions de formation liées à l'organisme de l'utilisateur connecté. NOTA : les paramètres sont cumulatifs et deux paramètres incompatibles renverront un résultat vide. Via OAuth2, cet appel nécessite le scope 'trainingaction:read'.

        Endpoint: ``GET /api/trainingActions``
        """
        return self._client._request(
            method="GET",
            url="/api/trainingActions",
            params={
                k: v
                for k, v in {
                    "order": order,
                    "proposalCode": proposal_code,
                    "proposalId": proposal_id,
                    "certifInfo": certif_info,
                    "siret": siret,
                    "trainingId": training_id,
                    "state": state,
                    "eligible": eligible,
                    "query": query,
                    "dataProvider": data_provider,
                    "limit": limit,
                    "page": page,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_trainingaction_create(self, body: Any = None, **kwargs: Any) -> Any:
        """Créer une action de formation (BETA)

        Créer une action de formation, dans un premier temps uniquement dans le catalogue interne Wedof. Via OAuth2, cet appel nécessite le scope 'trainingAction:write'

        Endpoint: ``POST /api/trainingActions``
        """
        return self._client._request(
            method="POST",
            url="/api/trainingActions",
            params={},
            json=body,
            **kwargs,
        )

    def delete_app_api_trainingaction_delete(self, id: str, **kwargs: Any) -> Any:
        """Supprimer une action de formation (BETA)

        Supprime une action de formation par son ID, dans un premier temps uniquement dans le catalogue interne Wedof. Via OAuth2, cet appel nécessite le scope 'trainingAction:write'.

        Endpoint: ``DELETE /api/trainingActions/{id}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/trainingActions/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )
