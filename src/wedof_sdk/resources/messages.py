from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class MessagesResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def post_app_application_messagetemplates_message_create(
        self, body: Any = None, **kwargs: Any
    ) -> Any:
        """Envoyer un message (email ou sms).

        Permet de créer et d'envoyer un message.

        Endpoint: ``POST /api/messages``
        """
        return self._client._request(
            method="POST",
            url="/api/messages",
            params={},
            json=body,
            **kwargs,
        )
