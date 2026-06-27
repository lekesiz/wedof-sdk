from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class SurveysResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_certificationfoldersurvey_show(
        self, certification_folder_external_id: str, **kwargs: Any
    ) -> Any:
        """Récupérer une enquête

        Récupérer une enquête associée à un dossier de certification. L'entityId correspond à l'externalId du dossier de certification.

        Endpoint: ``GET /api/surveys/{certificationFolderExternalId}``
        """
        return self._client._request(
            method="GET",
            url="/api/surveys/{certificationFolderExternalId}".format(
                **{"certificationFolderExternalId": certification_folder_external_id}
            ),
            params={},
            **kwargs,
        )

    def get_app_api_certificationfoldersurvey_list(
        self,
        order: Any | None = None,
        certif_info: str | None = None,
        state: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister les enquêtes selon des critères

        Récupérer l'ensemble des enquêtes de l'organisme de l'utilisateur connecté.

        Endpoint: ``GET /api/surveys``
        """
        return self._client._request(
            method="GET",
            url="/api/surveys",
            params={
                k: v
                for k, v in {
                    "order": order,
                    "certifInfo": certif_info,
                    "state": state,
                    "limit": limit,
                    "page": page,
                }.items()
                if v is not None
            },
            **kwargs,
        )
