from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class UsersResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_user_me(self, **kwargs: Any) -> Any:
        """Récupérer l'utilisateur authentifié

        Récupérer le profil de l'utilisateur courant. Via OAuth2, cet appel nécessite le scope 'user:read'.

        Endpoint: ``GET /api/users/me``
        """
        return self._client._request(
            method="GET",
            url="/api/users/me",
            params={},
            **kwargs,
        )
