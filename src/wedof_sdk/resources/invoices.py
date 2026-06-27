from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class InvoicesResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def post_app_api_invoice_create(self, body: Any = None, **kwargs: Any) -> Any:
        """Créer une nouvelle facture

        Ajouter une nouvelle facture. L'entityId correspond à l'id du partenariat. Via OAuth2, 'certificationPartner:certifierEdit'

        Endpoint: ``POST /api/invoices``
        """
        return self._client._request(
            method="POST",
            url="/api/invoices",
            params={},
            json=body,
            **kwargs,
        )

    def get_app_api_invoice_list(
        self,
        entity_class: str,
        entity_id: str,
        limit: str | None = None,
        page: str | None = None,
        state: str | None = None,
        type: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister les factures d'un partenariat

        Récupère l'ensemble des factures liées à l'id d'un partenariat.

        Endpoint: ``GET /api/invoices/{entityClass}/{entityId}``
        """
        return self._client._request(
            method="GET",
            url="/api/invoices/{entityClass}/{entityId}".format(
                **{"entityClass": entity_class, "entityId": entity_id}
            ),
            params={
                k: v
                for k, v in {"limit": limit, "page": page, "state": state, "type": type}.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_invoice_create_1(
        self, entity_class: str, entity_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Créer une nouvelle facture

        Ajouter une nouvelle facture. L'entityId correspond à l'id du partenariat. Via OAuth2, 'certificationPartner:certifierEdit'

        Endpoint: ``POST /api/invoices/{entityClass}/{entityId}``
        """
        return self._client._request(
            method="POST",
            url="/api/invoices/{entityClass}/{entityId}".format(
                **{"entityClass": entity_class, "entityId": entity_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def get_app_api_invoice_show(self, id: str, **kwargs: Any) -> Any:
        """Récupérer une facture

        Récupérer une facture.

        Endpoint: ``GET /api/invoices/{id}``
        """
        return self._client._request(
            method="GET",
            url="/api/invoices/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def post_app_api_invoice_update(self, id: str, body: Any = None, **kwargs: Any) -> Any:
        """Mettre à jour une facture

        Mettre à jour une facture sur un partenariat. L'entityId correspond à l'id du partenariat. Via OAuth2, cet appel nécessite le scope 'certificationPartner:certifierEdit'

        Endpoint: ``POST /api/invoices/{id}``
        """
        return self._client._request(
            method="POST",
            url="/api/invoices/{id}".format(**{"id": id}),
            params={},
            json=body,
            **kwargs,
        )

    def delete_app_api_invoice_delete(self, id: str, **kwargs: Any) -> Any:
        """Supprimer une facture

        Supprimer une facture. Via OAuth2, cet appel nécessite le scope 'certificationPartner:certifierEdit'

        Endpoint: ``DELETE /api/invoices/{id}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/invoices/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def post_app_api_invoice_paid(self, id: str, **kwargs: Any) -> Any:
        """Marquer une facture comme payée

        Marquer une facture comme payée. Via OAuth2, cet appel nécessite le scope 'certificationPartner:certifierEdit'

        Endpoint: ``POST /api/invoices/{id}/paid``
        """
        return self._client._request(
            method="POST",
            url="/api/invoices/{id}/paid".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def post_app_api_invoice_canceled(self, id: str, **kwargs: Any) -> Any:
        """Marquer une facture comme annulée

        Marquer une facture comme annulée. Via OAuth2, cet appel nécessite le scope 'certificationPartner:certifierEdit'

        Endpoint: ``POST /api/invoices/{id}/canceled``
        """
        return self._client._request(
            method="POST",
            url="/api/invoices/{id}/canceled".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def post_app_api_invoice_waitingpayment(self, id: str, **kwargs: Any) -> Any:
        """Marquer une facture comme en attente de paiement

        Marquer une facture comme en attente de paiement. Via OAuth2, cet appel nécessite le scope 'certificationPartner:certifierEdit'

        Endpoint: ``POST /api/invoices/{id}/waitingPayment``
        """
        return self._client._request(
            method="POST",
            url="/api/invoices/{id}/waitingPayment".format(**{"id": id}),
            params={},
            **kwargs,
        )
