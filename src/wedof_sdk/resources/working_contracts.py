from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class WorkingContractsResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_workingcontract_list(
        self,
        registration_folder_external_id: str | None = None,
        certif_info: str | None = None,
        state: str | None = None,
        financer: str | None = None,
        siret: str | None = None,
        type: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister les contrats d'apprentissage

        Récupère l'ensemble des contrats d'apprentissage de l'organisme de l'utilisateur connecté.

        Endpoint: ``GET /api/workingContracts``
        """
        return self._client._request(
            method="GET",
            url="/api/workingContracts",
            params={
                k: v
                for k, v in {
                    "registrationFolderExternalId": registration_folder_external_id,
                    "certifInfo": certif_info,
                    "state": state,
                    "financer": financer,
                    "siret": siret,
                    "type": type,
                    "limit": limit,
                    "page": page,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_workingcontract_create(self, body: Any = None, **kwargs: Any) -> Any:
        """BETA : Créer un contrat d'apprentissage

        Créer un nouveau contrat d'apprentissage en brouillon, rattaché à un dossier de formation de type OpcoCfa.

        Endpoint: ``POST /api/workingContracts``
        """
        return self._client._request(
            method="POST",
            url="/api/workingContracts",
            params={},
            json=body,
            **kwargs,
        )

    def get_app_api_workingcontract_show(self, id: int, **kwargs: Any) -> Any:
        """Récupérer un contrat d'apprentissage via son id

        Récupérer un contrat d'apprentissage via son id.

        Endpoint: ``GET /api/workingContracts/{id}``
        """
        return self._client._request(
            method="GET",
            url="/api/workingContracts/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def delete_app_api_workingcontract_delete(self, id: int, **kwargs: Any) -> Any:
        """BETA : Supprimer un contrat d'apprentissage

        Supprimer un contrat d'apprentissage. Seuls les contrats à l'état 'draft' n'ayant pas été transmis à l'OPCO peuvent être supprimés.

        Endpoint: ``DELETE /api/workingContracts/{id}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/workingContracts/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def get_app_api_workingcontract_showraw(self, id: int, **kwargs: Any) -> Any:
        """BETA : Récupérer les données brutes OPCO du contrat d'apprentissage via son id

        BETA : Récupérer les données brutes OPCO du contrat d'apprentissage via son id.

        Endpoint: ``GET /api/workingContracts/{id}/raw``
        """
        return self._client._request(
            method="GET",
            url="/api/workingContracts/{id}/raw".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def post_app_api_workingcontract_submit(
        self, id: int, simulate: bool | None = None, body: Any = None, **kwargs: Any
    ) -> Any:
        """BETA : Soumettre un contrat d'apprentissage à l'OPCO

        Soumet un contrat d'apprentissage en brouillon à l'OPCO. Le contrat doit être à l'état 'draft' et ne pas avoir déjà été transmis. Les données brutes (draftRawData) sont validées avant l'envoi. Utilisez le paramètre 'simulate' pour valider les données sans effectuer la soumission.

        Endpoint: ``POST /api/workingContracts/{id}/submit``
        """
        return self._client._request(
            method="POST",
            url="/api/workingContracts/{id}/submit".format(**{"id": id}),
            params={k: v for k, v in {"simulate": simulate}.items() if v is not None},
            json=body,
            **kwargs,
        )
