from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class SubscriptionsResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_subscription_show_me_data_partner(self, **kwargs: Any) -> Any:
        """Récupérer l'abonnement de l'utilisateur authentifié

        Récupérer les informations de l'abonnement de l'utilisateur courant.

        Endpoint: ``GET /api/subscriptions/me``
        """
        return self._client._request(
            method="GET",
            url="/api/subscriptions/me",
            params={},
            **kwargs,
        )
