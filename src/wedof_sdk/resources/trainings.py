from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class TrainingsResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_training_show(self, external_id: str, data_provider: str, **kwargs: Any) -> Any:
        """Récupérer une formation

        Récupérer une formation par son ID. Via OAuth2, cet appel nécessite le scope 'training:read'.

        Endpoint: ``GET /api/trainings/{externalId}/{dataProvider}``
        """
        return self._client._request(
            method="GET",
            url="/api/trainings/{externalId}/{dataProvider}".format(
                **{"externalId": external_id, "dataProvider": data_provider}
            ),
            params={},
            **kwargs,
        )

    def get_app_api_training_show_1(self, external_id: str, **kwargs: Any) -> Any:
        """Récupérer une formation

        Récupérer une formation par son ID. Via OAuth2, cet appel nécessite le scope 'training:read'.

        Endpoint: ``GET /api/trainings/{externalId}``
        """
        return self._client._request(
            method="GET",
            url="/api/trainings/{externalId}".format(**{"externalId": external_id}),
            params={},
            **kwargs,
        )

    def get_app_api_training_list(
        self,
        order: Any | None = None,
        certif_info: str | None = None,
        siret: str | None = None,
        state: str | None = None,
        query: str | None = None,
        eligible: str | None = None,
        data_provider: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister toutes les formations de l'organisme de l'utilisateur courant. Peut aussi lister les formations de manière filtrée

        Récupère l'ensemble des formations liées à l'organisme de l'utilisateur connecté. NOTA : les paramètres sont cumulatifs et deux paramètres incompatibles renverront un résultat vide. Via OAuth2, cet appel nécessite le scope 'training:read'.

        Endpoint: ``GET /api/trainings``
        """
        return self._client._request(
            method="GET",
            url="/api/trainings",
            params={
                k: v
                for k, v in {
                    "order": order,
                    "certifInfo": certif_info,
                    "siret": siret,
                    "state": state,
                    "query": query,
                    "eligible": eligible,
                    "dataProvider": data_provider,
                    "limit": limit,
                    "page": page,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_training_create(self, body: Any = None, **kwargs: Any) -> Any:
        """Créer une formation (BETA)

        Créer une formation, dans un premier temps uniquement dans le catalogue interne Wedof. Via OAuth2, cet appel nécessite le scope 'training:write'

        Endpoint: ``POST /api/trainings``
        """
        return self._client._request(
            method="POST",
            url="/api/trainings",
            params={},
            json=body,
            **kwargs,
        )

    def delete_app_api_training_delete(self, id: str, **kwargs: Any) -> Any:
        """Supprimer une formation (BETA)

        Supprime une formation par son ID, dans un premier temps uniquement dans le catalogue interne Wedof. Via OAuth2, cet appel nécessite le scope 'training:write'.

        Endpoint: ``DELETE /api/trainings/{id}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/trainings/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )
