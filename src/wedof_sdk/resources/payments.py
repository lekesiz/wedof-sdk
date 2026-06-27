from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class PaymentsResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_payment_show(self, id: str, **kwargs: Any) -> Any:
        """Récupérer un paiement d'un dossier de formation

        Récupérer un paiement par son ID. Via OAuth2, cet appel nécessite le scope 'payment:read'.

        Endpoint: ``GET /api/payments/{id}``
        """
        return self._client._request(
            method="GET",
            url="/api/payments/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def get_app_api_payment_list(
        self,
        order: Any | None = None,
        format: Any | None = None,
        type: Any | None = None,
        state: Any | None = None,
        siret: str | None = None,
        since: str | None = None,
        registration_folder_id: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister tous les paiements de l'organisme de l'utilisateur courant. Peut aussi lister les paiements de manière filtrée

        Récupère l'ensemble des paiements liées à l'organisme de l'utilisateur connecté. NOTA : les paramètres sont cumulatifs et deux paramètres incompatibles renverront un résultat vide. Via OAuth2, cet appel nécessite le scope 'payment:read'.

        Endpoint: ``GET /api/payments``
        """
        return self._client._request(
            method="GET",
            url="/api/payments",
            params={
                k: v
                for k, v in {
                    "order": order,
                    "format": format,
                    "type": type,
                    "state": state,
                    "siret": siret,
                    "since": since,
                    "registrationFolderId": registration_folder_id,
                    "limit": limit,
                    "page": page,
                }.items()
                if v is not None
            },
            **kwargs,
        )
