from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class RegistrationFoldersReasonsResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_registrationfolderreason_list(
        self, type: Any | None = None, with_obsoletes: str | None = None, **kwargs: Any
    ) -> Any:
        """Lister les raisons liées aux actions cancel/refuse/terminate de '/api/registrationFolders'

        Récupère les raisons possible pour le refus d'un dossier, l'annulation d'un dossier ou la fin de formation d'un dossier.

        Endpoint: ``GET /api/registrationFoldersReasons``
        """
        return self._client._request(
            method="GET",
            url="/api/registrationFoldersReasons",
            params={
                k: v
                for k, v in {"type": type, "withObsoletes": with_obsoletes}.items()
                if v is not None
            },
            **kwargs,
        )
