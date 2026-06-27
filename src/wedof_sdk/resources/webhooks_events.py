from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class WebhooksEventsResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_webhook_getevents(self, **kwargs: Any) -> Any:
        """Lister tous les types d'évènements pour le déclenchement des webhooks

        Récupère l'ensemble des types d'évènements registrationFolder, registrationFolderAlert, certificationFolder, registrationFolderBilling, certificationPartner, certification, evaluation, certificationFolderSurvey, organism, workingContract

        Endpoint: ``GET /api/webhooks-events``
        """
        return self._client._request(
            method="GET",
            url="/api/webhooks-events",
            params={},
            **kwargs,
        )
