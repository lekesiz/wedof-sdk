from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class ProposalsResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_by_id(self, id: str, **kwargs: Any) -> Any:
        """Récupérer une proposition

        Récupérer une proposition par son ID. Via OAuth2, cet appel nécessite le scope 'proposal:read'.

        Endpoint: ``GET /api/proposals/{id}``
        """
        return self._client._request(
            method="GET",
            url="/api/proposals/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def put_update_by_id(self, code: str, id: str, body: Any = None, **kwargs: Any) -> Any:
        """Mettre à jour une proposition via son id

        Mettre à jour une proposition.

        Endpoint: ``PUT /api/proposals/{id}``
        """
        return self._client._request(
            method="PUT",
            url="/api/proposals/{id}".format(**{"code": code, "id": id}),
            params={},
            json=body,
            **kwargs,
        )

    def post_update_by_id(self, code: str, id: str, body: Any = None, **kwargs: Any) -> Any:
        """Mettre à jour une proposition via son id

        Mettre à jour une proposition.

        Endpoint: ``POST /api/proposals/{id}``
        """
        return self._client._request(
            method="POST",
            url="/api/proposals/{id}".format(**{"code": code, "id": id}),
            params={},
            json=body,
            **kwargs,
        )

    def get_by_code(self, id: str, code: str, **kwargs: Any) -> Any:
        """Récupérer une proposition

        Récupérer une proposition par son ID. Via OAuth2, cet appel nécessite le scope 'proposal:read'.

        Endpoint: ``GET /api/proposals/{code}``
        """
        return self._client._request(
            method="GET",
            url="/api/proposals/{code}".format(**{"id": id, "code": code}),
            params={},
            **kwargs,
        )

    def put_update_by_code(self, code: str, body: Any = None, **kwargs: Any) -> Any:
        """Mettre à jour une proposition via son code

        Mettre à jour une proposition.

        Endpoint: ``PUT /api/proposals/{code}``
        """
        return self._client._request(
            method="PUT",
            url="/api/proposals/{code}".format(**{"code": code}),
            params={},
            json=body,
            **kwargs,
        )

    def post_update_by_code(self, code: str, body: Any = None, **kwargs: Any) -> Any:
        """Mettre à jour une proposition via son code

        Mettre à jour une proposition.

        Endpoint: ``POST /api/proposals/{code}``
        """
        return self._client._request(
            method="POST",
            url="/api/proposals/{code}".format(**{"code": code}),
            params={},
            json=body,
            **kwargs,
        )

    def delete_app_api_proposal_delete(self, code: str, **kwargs: Any) -> Any:
        """Supprimer une proposition

        Supprimer une proposition via le code. Via OAuth2, cet appel nécessite le scope 'proposal:write'.

        Endpoint: ``DELETE /api/proposals/{code}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/proposals/{code}".format(**{"code": code}),
            params={},
            **kwargs,
        )

    def get_app_api_proposal_list(
        self,
        query: str | None = None,
        is_individual: str | None = None,
        state: str | None = None,
        metadata: str | None = None,
        format: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        csv_columns: str | None = None,
        column_id: str | None = None,
        sort: str | None = None,
        order: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister toutes les propositions  pour l'organisme de l'utilisateur courant

        Récupère l'ensemble des propositions de l'organisme de l'utilisateur connecté. Via OAuth2, cet appel nécessite le scope 'proposal:read'.

        Endpoint: ``GET /api/proposals``
        """
        return self._client._request(
            method="GET",
            url="/api/proposals",
            params={
                k: v
                for k, v in {
                    "query": query,
                    "isIndividual": is_individual,
                    "state": state,
                    "metadata": metadata,
                    "format": format,
                    "limit": limit,
                    "page": page,
                    "csvColumns": csv_columns,
                    "columnId": column_id,
                    "sort": sort,
                    "order": order,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_proposal_create(self, body: Any = None, **kwargs: Any) -> Any:
        """Créer une nouvelle proposition

        Créer une nouvelle proposition. Via OAuth2, cet appel nécessite le scope 'proposal:write'

        Endpoint: ``POST /api/proposals``
        """
        return self._client._request(
            method="POST",
            url="/api/proposals",
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_proposal_viewed(self, code: str, **kwargs: Any) -> Any:
        """Passer à l'état 'lue'

        Passer à l'état 'lue'. Via OAuth2, cet appel nécessite le scope 'proposal:write'.

        Endpoint: ``POST /api/proposals/{code}/viewed``
        """
        return self._client._request(
            method="POST",
            url="/api/proposals/{code}/viewed".format(**{"code": code}),
            params={},
            **kwargs,
        )

    def post_app_api_proposal_active(self, code: str, **kwargs: Any) -> Any:
        """Passer à l'état 'active'

        Passer à l'état 'active'. Via OAuth2, cet appel nécessite le scope 'proposal:write'.

        Endpoint: ``POST /api/proposals/{code}/active``
        """
        return self._client._request(
            method="POST",
            url="/api/proposals/{code}/active".format(**{"code": code}),
            params={},
            **kwargs,
        )

    def post_app_api_proposal_refused(self, code: str, **kwargs: Any) -> Any:
        """Passer à l'état 'refused'

        Passer à l'état 'refused'. Via OAuth2, cet appel nécessite le scope 'proposal:write'.

        Endpoint: ``POST /api/proposals/{code}/refused``
        """
        return self._client._request(
            method="POST",
            url="/api/proposals/{code}/refused".format(**{"code": code}),
            params={},
            **kwargs,
        )

    def post_app_api_proposal_draft(self, code: str, **kwargs: Any) -> Any:
        """Passer à l'état 'draft'

        Passer à l'état 'draft'. Via OAuth2, cet appel nécessite le scope 'proposal:write'.

        Endpoint: ``POST /api/proposals/{code}/draft``
        """
        return self._client._request(
            method="POST",
            url="/api/proposals/{code}/draft".format(**{"code": code}),
            params={},
            **kwargs,
        )
