from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class WebhooksResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_delivery_listbywebhook(
        self, id: str, limit: str | None = None, page: str | None = None, **kwargs: Any
    ) -> Any:
        """Récupérer les deliveries d'un Webhook

        Renvoie la liste des deliveries récent du Webhook (les anciens sont supprimés après une certaine période)

        Endpoint: ``GET /api/webhooks/{id}/deliveries``
        """
        return self._client._request(
            method="GET",
            url="/api/webhooks/{id}/deliveries".format(**{"id": id}),
            params={k: v for k, v in {"limit": limit, "page": page}.items() if v is not None},
            **kwargs,
        )

    def post_app_api_delivery_retrybywebhook(self, id: str, id_delivery: str, **kwargs: Any) -> Any:
        """Rejouer un delivery

        Renvoie le delivery à l'adresse du Webhook

        Endpoint: ``POST /api/webhooks/{id}/delivery/{idDelivery}/retry``
        """
        return self._client._request(
            method="POST",
            url="/api/webhooks/{id}/delivery/{idDelivery}/retry".format(
                **{"id": id, "idDelivery": id_delivery}
            ),
            params={},
            **kwargs,
        )

    def get_app_api_webhook_list(
        self,
        enabled: Any | None = None,
        order: Any | None = None,
        siret: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister tous les webhooks pour l'organisme de l'utilisateur courant

        Récupère l'ensemble des webhooks de l'utilisateur connecté. NOTA : les paramètres sont cumulatifs et deux paramètres incompatibles renverront un résultat vide. Via OAuth2, cet appel nécessite le scope 'webhook:read'.

        Endpoint: ``GET /api/webhooks``
        """
        return self._client._request(
            method="GET",
            url="/api/webhooks",
            params={
                k: v
                for k, v in {
                    "enabled": enabled,
                    "order": order,
                    "siret": siret,
                    "limit": limit,
                    "page": page,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_webhook_create(
        self, siret: str | None = None, body: Any = None, **kwargs: Any
    ) -> Any:
        """Création d'un webhook

        Crée un nouveau webhook. Via OAuth2, cet appel nécessite le scope 'webhook:write'.

        Endpoint: ``POST /api/webhooks``
        """
        return self._client._request(
            method="POST",
            url="/api/webhooks",
            params={k: v for k, v in {"siret": siret}.items() if v is not None},
            json=body,
            **kwargs,
        )

    def get_app_api_webhook_show(self, id: str, **kwargs: Any) -> Any:
        """Récupérer un webhook

        Récupérer un webhook par son ID. Via OAuth2, cet appel nécessite le scope 'webhook:read'.

        Endpoint: ``GET /api/webhooks/{id}``
        """
        return self._client._request(
            method="GET",
            url="/api/webhooks/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def put_app_api_webhook_update(self, id: str, body: Any = None, **kwargs: Any) -> Any:
        """Mettre à jour un webhook

        Mettre à jour un webhook par son ID. Via OAuth2, cet appel nécessite le scope 'webhook:write'.

        Endpoint: ``PUT /api/webhooks/{id}``
        """
        return self._client._request(
            method="PUT",
            url="/api/webhooks/{id}".format(**{"id": id}),
            params={},
            json=body,
            **kwargs,
        )

    def delete_app_api_webhook_delete(self, id: str, **kwargs: Any) -> Any:
        """Supprimer un webhook

        Supprime un webhook par son ID. Via OAuth2, cet appel nécessite le scope 'webhook:write'.

        Endpoint: ``DELETE /api/webhooks/{id}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/webhooks/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def post_app_api_webhook_disable(self, id: str, **kwargs: Any) -> Any:
        """Désactiver un webhook

        Désactiver un webhook par son ID. Via OAuth2, cet appel nécessite le scope 'webhook:write'.

        Endpoint: ``POST /api/webhooks/{id}/disable``
        """
        return self._client._request(
            method="POST",
            url="/api/webhooks/{id}/disable".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def post_app_api_webhook_enable(self, id: str, **kwargs: Any) -> Any:
        """Activer un webhook

        Active un webhook par son ID. Via OAuth2, cet appel nécessite le scope 'webhook:write'.

        Endpoint: ``POST /api/webhooks/{id}/enable``
        """
        return self._client._request(
            method="POST",
            url="/api/webhooks/{id}/enable".format(**{"id": id}),
            params={},
            **kwargs,
        )
