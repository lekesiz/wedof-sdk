from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class JurySessionsResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_jurysession_show(self, external_id: str, **kwargs: Any) -> Any:
        """Récupérer une session de jury.

        Récupérer une session de jury par son ExternalId.

        Endpoint: ``GET /api/jurySessions/{externalId}``
        """
        return self._client._request(
            method="GET",
            url="/api/jurySessions/{externalId}".format(**{"externalId": external_id}),
            params={},
            **kwargs,
        )

    def put_app_api_jurysession_update(
        self, external_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Mettre à jour une session de jury

        Endpoint: ``PUT /api/jurySessions/{externalId}``
        """
        return self._client._request(
            method="PUT",
            url="/api/jurySessions/{externalId}".format(**{"externalId": external_id}),
            params={},
            json=body,
            **kwargs,
        )

    def delete_app_api_jurysession_delete(self, external_id: str, **kwargs: Any) -> Any:
        """Supprimer une session de jury

        Supprimer une session de jury via son externalId.

        Endpoint: ``DELETE /api/jurySessions/{externalId}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/jurySessions/{externalId}".format(**{"externalId": external_id}),
            params={},
            **kwargs,
        )

    def get_app_api_jurysession_list(
        self,
        certification_folder_external_id: str | None = None,
        certif_info: str | None = None,
        siret: str | None = None,
        state: str | None = None,
        type: str | None = None,
        location: str | None = None,
        access_modalities: str | None = None,
        query: str | None = None,
        allow_visibility_attendee: str | None = None,
        allow_visibility_partner: str | None = None,
        selectable_by_partner: str | None = None,
        selectable_by_candidate: str | None = None,
        available_for_certification_folder: str | None = None,
        period: str | None = None,
        since: str | None = None,
        until: str | None = None,
        filter_on_date: str | None = None,
        message_state: str | None = None,
        message_template: str | None = None,
        grades: str | None = None,
        sort: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        order: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister les session de jury selon des critères.

        Récupère l'ensemble des session de jury de l'organisme courant. NOTA : les paramètres sont cumulatifs et deux paramètres incompatibles renverront un résultat vide.

        Endpoint: ``GET /api/jurySessions``
        """
        return self._client._request(
            method="GET",
            url="/api/jurySessions",
            params={
                k: v
                for k, v in {
                    "certificationFolderExternalId": certification_folder_external_id,
                    "certifInfo": certif_info,
                    "siret": siret,
                    "state": state,
                    "type": type,
                    "location": location,
                    "accessModalities": access_modalities,
                    "query": query,
                    "allowVisibilityAttendee": allow_visibility_attendee,
                    "allowVisibilityPartner": allow_visibility_partner,
                    "selectableByPartner": selectable_by_partner,
                    "selectableByCandidate": selectable_by_candidate,
                    "availableForCertificationFolder": available_for_certification_folder,
                    "period": period,
                    "since": since,
                    "until": until,
                    "filterOnDate": filter_on_date,
                    "messageState": message_state,
                    "messageTemplate": message_template,
                    "grades": grades,
                    "sort": sort,
                    "limit": limit,
                    "page": page,
                    "order": order,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_jurysession_create(self, body: Any = None, **kwargs: Any) -> Any:
        """Créer une session de jury

        Endpoint: ``POST /api/jurySessions``
        """
        return self._client._request(
            method="POST",
            url="/api/jurySessions",
            params={},
            json=body,
            **kwargs,
        )

    def in_progress(self, external_id: str, **kwargs: Any) -> Any:
        """Déclarer la session de jury à l'état en cours.

        Endpoint: ``POST /api/jurySessions/{externalId}/inProgress``
        """
        return self._client._request(
            method="POST",
            url="/api/jurySessions/{externalId}/inProgress".format(**{"externalId": external_id}),
            params={},
            **kwargs,
        )

    def terminated(self, external_id: str, **kwargs: Any) -> Any:
        """Déclarer la session de jury à l'état terminée.

        Endpoint: ``POST /api/jurySessions/{externalId}/terminated``
        """
        return self._client._request(
            method="POST",
            url="/api/jurySessions/{externalId}/terminated".format(**{"externalId": external_id}),
            params={},
            **kwargs,
        )

    def cancelled(self, external_id: str, **kwargs: Any) -> Any:
        """Déclarer la session de jury à l'état annulée.

        Endpoint: ``POST /api/jurySessions/{externalId}/cancelled``
        """
        return self._client._request(
            method="POST",
            url="/api/jurySessions/{externalId}/cancelled".format(**{"externalId": external_id}),
            params={},
            **kwargs,
        )

    def scheduled(self, external_id: str, **kwargs: Any) -> Any:
        """Déclarer la session de jury à l'état programmée.

        Endpoint: ``POST /api/jurySessions/{externalId}/scheduled``
        """
        return self._client._request(
            method="POST",
            url="/api/jurySessions/{externalId}/scheduled".format(**{"externalId": external_id}),
            params={},
            **kwargs,
        )

    def get_app_api_jurysession_getcertificationfolders(
        self, external_id: str, **kwargs: Any
    ) -> Any:
        """Récupérer les dossiers de certification associés à la session de jury.

        Récupérer les dossiers de certification associés à la session de jury par son externalId.

        Endpoint: ``GET /api/jurySessions/{externalId}/certificationFolders``
        """
        return self._client._request(
            method="GET",
            url="/api/jurySessions/{externalId}/certificationFolders".format(
                **{"externalId": external_id}
            ),
            params={},
            **kwargs,
        )

    def post_app_api_jurysession_addcertificationfolder(
        self, external_id: str, certification_folder_external_id: str, **kwargs: Any
    ) -> Any:
        """Associer un dossier de certification à une session de jury.

        Associer un dossier de certification (externalId) à une session de jury (externalId).

        Endpoint: ``POST /api/jurySessions/{externalId}/certificationFolders/{certificationFolderExternalId}``
        """
        return self._client._request(
            method="POST",
            url="/api/jurySessions/{externalId}/certificationFolders/{certificationFolderExternalId}".format(
                **{
                    "externalId": external_id,
                    "certificationFolderExternalId": certification_folder_external_id,
                }
            ),
            params={},
            **kwargs,
        )

    def delete_app_api_jurysession_removecertificationfolder(
        self, external_id: str, certification_folder_external_id: str, **kwargs: Any
    ) -> Any:
        """Supprimer le dossier de certification de la session de jury.

        Supprimer le dossier de certification (externalId) de la session de jury (externalId).

        Endpoint: ``DELETE /api/jurySessions/{externalId}/certificationFolders/{certificationFolderExternalId}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/jurySessions/{externalId}/certificationFolders/{certificationFolderExternalId}".format(
                **{
                    "externalId": external_id,
                    "certificationFolderExternalId": certification_folder_external_id,
                }
            ),
            params={},
            **kwargs,
        )
