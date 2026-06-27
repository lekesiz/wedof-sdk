from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class AttendeesResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_by_phone_number(self, phone_number: str, **kwargs: Any) -> Any:
        """Récupérer un apprenant

        Récupérer un apprenant par son numéro de téléphone de portable. !! Attention il est possible qu'il existe plus d'un apprenant avec ce numéro de téléphone. Pour obtenir les données de l'apprenant que vous requêtez, préférez le endpoint '/api/attendees/{id}'.

        Endpoint: ``GET /api/attendees/{phoneNumber}``
        """
        return self._client._request(
            method="GET",
            url="/api/attendees/{phoneNumber}".format(**{"phoneNumber": phone_number}),
            params={},
            **kwargs,
        )

    def get_by_email(self, email: str, **kwargs: Any) -> Any:
        """Récupérer un apprenant

        Récupérer un apprenant par son email. !! Attention il est possible qu'il existe plus d'un apprenant avec cette adresse email. Pour obtenir les données de l'apprenant que vous requêtez, préférez le endpoint '/api/attendees/{id}'. Si vous ne connaissez pas l'ID, utilisez la méthode liste /api/attendees?query={email}.

        Endpoint: ``GET /api/attendees/{email}``
        """
        return self._client._request(
            method="GET",
            url="/api/attendees/{email}".format(**{"email": email}),
            params={},
            **kwargs,
        )

    def get_show_attendee_by_id(self, id: str, **kwargs: Any) -> Any:
        """Récupérer un apprenant

        Récupérer un apprenant par son identifiant unique.

        Endpoint: ``GET /api/attendees/{id}``
        """
        return self._client._request(
            method="GET",
            url="/api/attendees/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def put_app_api_attendee_update(self, id: str, body: Any = None, **kwargs: Any) -> Any:
        """Mettre à jour un apprenant

        Mettre à jour un apprenant. Via OAuth2, cet appel nécessite le scope 'attendee:write'

        Endpoint: ``PUT /api/attendees/{id}``
        """
        return self._client._request(
            method="PUT",
            url="/api/attendees/{id}".format(**{"id": id}),
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_attendee_update(self, id: str, body: Any = None, **kwargs: Any) -> Any:
        """Mettre à jour un apprenant

        Mettre à jour un apprenant. Via OAuth2, cet appel nécessite le scope 'attendee:write'

        Endpoint: ``POST /api/attendees/{id}``
        """
        return self._client._request(
            method="POST",
            url="/api/attendees/{id}".format(**{"id": id}),
            params={},
            json=body,
            **kwargs,
        )

    def get_app_api_attendee_list(
        self,
        order: Any | None = None,
        query: str | None = None,
        sort: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister tous les apprenants pour l'organisme de l'utilisateur courant

        Récupère l'ensemble des apprenants de l'organisme de l'utilisateur connecté.

        Endpoint: ``GET /api/attendees``
        """
        return self._client._request(
            method="GET",
            url="/api/attendees",
            params={
                k: v
                for k, v in {
                    "order": order,
                    "query": query,
                    "sort": sort,
                    "limit": limit,
                    "page": page,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_attendee_create(self, body: Any = None, **kwargs: Any) -> Any:
        """Créer un nouvel apprenant

        Créer un nouvel apprenant. Via OAuth2, cet appel nécessite le scope 'attendee:write'

        Endpoint: ``POST /api/attendees``
        """
        return self._client._request(
            method="POST",
            url="/api/attendees",
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_attendee_update_1(
        self, entity_class: str, entity_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Mettre à jour un apprenant depuis une entité

        Mettre à jour un apprenant. Via OAuth2, cet appel nécessite le scope 'attendee:write'

        Endpoint: ``POST /api/attendees/{entityClass}/{entityId}/updateIdentificationData``
        """
        return self._client._request(
            method="POST",
            url="/api/attendees/{entityClass}/{entityId}/updateIdentificationData".format(
                **{"entityClass": entity_class, "entityId": entity_id}
            ),
            params={},
            json=body,
            **kwargs,
        )
