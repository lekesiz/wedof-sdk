from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class ActivitiesResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_activity_list(
        self,
        entity_class: str,
        entity_id: str,
        qualiopi: str | None = None,
        qualiopi_indicators: str | None = None,
        type: str | None = None,
        done: str | None = None,
        format: str | None = None,
        csv_columns: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister les activités d'un dossier de formation ou de certification ou un partenariat ou une proposition

        Récupère l'ensemble des activités liées à un dossier. L'entityId correspond à l'externalId du dossier de formation ou de l'externalId du dossier de certification ou de l'id d'un partenariat ou du code d'une proposition.

        Endpoint: ``GET /api/activities/{entityClass}/{entityId}``
        """
        return self._client._request(
            method="GET",
            url="/api/activities/{entityClass}/{entityId}".format(
                **{"entityClass": entity_class, "entityId": entity_id}
            ),
            params={
                k: v
                for k, v in {
                    "qualiopi": qualiopi,
                    "qualiopiIndicators": qualiopi_indicators,
                    "type": type,
                    "done": done,
                    "format": format,
                    "csvColumns": csv_columns,
                    "limit": limit,
                    "page": page,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_activity_create(
        self, entity_class: str, entity_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Créer une nouvelle activité

        Créer une nouvelle activité sur un dossier de formation ou de certification ou un partenariat ou une proposition. L'entityId correspond à l'externalId du dossier de formation ou de l'externalId du dossier de certification ou de l'id du partenariat ou du code de la proposition. Via OAuth2, cet appel nécessite le scope 'certificationfolder:write' ou le scope 'proposal:write' ou le scope 'certificationPartner:certifierEdit' ou le scope 'registrationFolder:write'

        Endpoint: ``POST /api/activities/{entityClass}/{entityId}``
        """
        return self._client._request(
            method="POST",
            url="/api/activities/{entityClass}/{entityId}".format(
                **{"entityClass": entity_class, "entityId": entity_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def put_app_api_activity_update(self, id: str, body: Any = None, **kwargs: Any) -> Any:
        """Mettre à jour une activité

        Mettre à jour une activité sur un dossier de formation ou de certification ou un partenariat ou une proposition.

        Endpoint: ``PUT /api/activities/{id}``
        """
        return self._client._request(
            method="PUT",
            url="/api/activities/{id}".format(**{"id": id}),
            params={},
            json=body,
            **kwargs,
        )

    def delete_app_api_activity_delete(self, id: str, **kwargs: Any) -> Any:
        """Supprimer une activité / tâche

        Supprimer une activité / tâche.

        Endpoint: ``DELETE /api/activities/{id}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/activities/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def post_app_api_activity_move(self, id: str, body: Any = None, **kwargs: Any) -> Any:
        """Déplacer une activité/tâche

        Déplacer une activité/tâche vers un dossier de formation ou de certification.

        Endpoint: ``POST /api/activities/{id}/move``
        """
        return self._client._request(
            method="POST",
            url="/api/activities/{id}/move".format(**{"id": id}),
            params={},
            json=body,
            **kwargs,
        )
