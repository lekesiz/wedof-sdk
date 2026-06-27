from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class CertificationFoldersResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def post_app_api_certificationfolder_generateattendeemagiclink(
        self, external_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Générer un lien de connexion pour le candidat

        Génère un lien magique permettant au candidat de se connecter directement à son espace sur le dossier indiqué. Réservé à l'organisme certificateur propriétaire du dossier. Le lien retourné peut être transmis au candidat par le canal de votre choix.

        Endpoint: ``POST /api/certificationFolders/{externalId}/generateAttendeeMagicLink``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationFolders/{externalId}/generateAttendeeMagicLink".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def get_app_api_certificationfolder_getexternalid(self, id: str, **kwargs: Any) -> Any:
        """Récupérer l'externalId d'un dossier de certification.

        Récupérer l'externalId d'un dossier de certification par son id. Via OAuth2, cet appel nécessite le scope 'certificationFolder:read'.

        Endpoint: ``GET /api/certificationFolders/{id}/getExternalId``
        """
        return self._client._request(
            method="GET",
            url="/api/certificationFolders/{id}/getExternalId".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def get_id_show(self, external_id: str, **kwargs: Any) -> Any:
        """Récupérer un dossier de certification.

        Récupérer un dossier de certification par son ExternalId. Via OAuth2, cet appel nécessite le scope 'certificationFolder:read'.

        Endpoint: ``GET /api/certificationFolders/{externalId}``
        """
        return self._client._request(
            method="GET",
            url="/api/certificationFolders/{externalId}".format(**{"externalId": external_id}),
            params={},
            **kwargs,
        )

    def put_update(self, external_id: str, body: Any = None, **kwargs: Any) -> Any:
        """Mettre à jour un dossier de certification.

        Mettre à jour un dossier de certification. Via OAuth2, cet appel nécessite le scope 'certificationFolder:write'.

        Endpoint: ``PUT /api/certificationFolders/{externalId}``
        """
        return self._client._request(
            method="PUT",
            url="/api/certificationFolders/{externalId}".format(**{"externalId": external_id}),
            params={},
            json=body,
            **kwargs,
        )

    def get_list(
        self,
        order: Any | None = None,
        siret: str | None = None,
        registration_folder_state: str | None = None,
        data_provider: str | None = None,
        registration_folder_completion_rate: str | None = None,
        state: str | None = None,
        certif_info: str | None = None,
        skill_sets: str | None = None,
        cdc_state: str | None = None,
        cdc_compliant: str | None = None,
        cdc_to_export: str | None = None,
        cdc_excluded: str | None = None,
        cdc_file: str | None = None,
        access_modality: str | None = None,
        message_state: str | None = None,
        message_template: str | None = None,
        survey: str | None = None,
        tags: str | None = None,
        tags_excluded: str | None = None,
        metadata: str | None = None,
        metadata_excluded: str | None = None,
        certificate_print_data: str | None = None,
        jury_session: str | None = None,
        available_for_jury_session: str | None = None,
        jury_session_external_id: str | None = None,
        query: str | None = None,
        period: str | None = None,
        since: str | None = None,
        until: str | None = None,
        filter_on_state_date: str | None = None,
        sort: str | None = None,
        format: str | None = None,
        csv_columns: str | None = None,
        column_id: str | None = None,
        find_potential_duplicates: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister les dossiers de certification selon des critères.

        Récupère l'ensemble des dossiers de certification en fonction du siret (utiliser 'siret=all' pour tous les dossiers) et du certifInfo. NOTA : les paramètres sont cumulatifs et deux paramètres incompatibles renverront un résultat vide. Via OAuth2, cet appel nécessite le scope 'certificationFolder:read'.

        Endpoint: ``GET /api/certificationFolders``
        """
        return self._client._request(
            method="GET",
            url="/api/certificationFolders",
            params={
                k: v
                for k, v in {
                    "order": order,
                    "siret": siret,
                    "registrationFolderState": registration_folder_state,
                    "dataProvider": data_provider,
                    "registrationFolderCompletionRate": registration_folder_completion_rate,
                    "state": state,
                    "certifInfo": certif_info,
                    "skillSets": skill_sets,
                    "cdcState": cdc_state,
                    "cdcCompliant": cdc_compliant,
                    "cdcToExport": cdc_to_export,
                    "cdcExcluded": cdc_excluded,
                    "cdcFile": cdc_file,
                    "accessModality": access_modality,
                    "messageState": message_state,
                    "messageTemplate": message_template,
                    "survey": survey,
                    "tags": tags,
                    "tagsExcluded": tags_excluded,
                    "metadata": metadata,
                    "metadataExcluded": metadata_excluded,
                    "certificatePrintData": certificate_print_data,
                    "jurySession": jury_session,
                    "availableForJurySession": available_for_jury_session,
                    "jurySessionExternalId": jury_session_external_id,
                    "query": query,
                    "period": period,
                    "since": since,
                    "until": until,
                    "filterOnStateDate": filter_on_state_date,
                    "sort": sort,
                    "format": format,
                    "csvColumns": csv_columns,
                    "columnId": column_id,
                    "findPotentialDuplicates": find_potential_duplicates,
                    "limit": limit,
                    "page": page,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_certificationfolder_create(self, body: Any = None, **kwargs: Any) -> Any:
        """Créer un dossier de certification pour un candidat libre

        Créer un nouveau dossier de certification sans formation associée (uniquement pour les candidats libres). S'il y a un dossier de formation, passez pas la synchronisation automatique (CPF, Apprentissage) ou création du dossier de certification avec sa formation (endpoint createWithRegistrationFolder) pour les autres financements. Via OAuth2, cet appel nécessite le scope 'certificationfolder:write'

        Endpoint: ``POST /api/certificationFolders``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationFolders",
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_certificationfolder_createfromregistrationfolder(
        self, body: Any = None, **kwargs: Any
    ) -> Any:
        """Créer un dossier de certification avec sa formation

        Créer un nouveau dossier de certification avec les données de formation, essentiel pour définir les voies d'accès. Cela crée un dossier de formation associé. Ne pas utiliser si un dossier de formation existe déjà par ailleurs. Via OAuth2, cet appel nécessite le scope 'certificationfolder:write'

        Endpoint: ``POST /api/certificationFolders/createWithRegistrationFolder``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationFolders/createWithRegistrationFolder",
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_certificationfolder_updateasync_1(
        self, body: Any = None, **kwargs: Any
    ) -> Any:
        """Modifier le prix d'un lot de dossiers.

        Procéder à la modification du prix de plusieurs dossiers. Via OAuth2, cet appel nécessite le scope 'certificationFolder:write'.

        Endpoint: ``POST /api/certificationFolders/updateAsync``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationFolders/updateAsync",
            params={},
            json=body,
            **kwargs,
        )

    def to_register(self, external_id: str, **kwargs: Any) -> Any:
        """Déclarer que le candidat a été enregistré pour passer l'examen.

        Déclarer que le candidat lié au dossier a été enregistré pour passer l'examen de certification. Via OAuth2, cet appel nécessite le scope 'certificationFolder:write'.

        Endpoint: ``POST /api/certificationFolders/{externalId}/toRegister``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationFolders/{externalId}/toRegister".format(
                **{"externalId": external_id}
            ),
            params={},
            **kwargs,
        )

    def refuse(self, external_id: str, body: Any = None, **kwargs: Any) -> Any:
        """Refuser le dossier de certification du candidat

        Le certificateur déclare ne pas accepter de faire passer l'examen au candidat. Via OAuth2, cet appel nécessite le scope 'certificationFolder:write'.

        Endpoint: ``POST /api/certificationFolders/{externalId}/refuse``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationFolders/{externalId}/refuse".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def register(self, external_id: str, body: Any = None, **kwargs: Any) -> Any:
        """Déclarer que le candidat a été enregistré pour passer l'examen.

        Déclarer que le candidat lié au dossier a été enregistré pour passer l'examen de certification. Via OAuth2, cet appel nécessite le scope 'certificationFolder:write'.

        Endpoint: ``POST /api/certificationFolders/{externalId}/register``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationFolders/{externalId}/register".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def take(self, external_id: str, body: Any = None, **kwargs: Any) -> Any:
        """Déclarer que le candidat est prêt à passer l'examen.

        Déclarer que le candidat lié au dossier est prêt à passer l'examen de certification. Via OAuth2, cet appel nécessite le scope 'certificationFolder:write'.

        Endpoint: ``POST /api/certificationFolders/{externalId}/take``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationFolders/{externalId}/take".format(**{"externalId": external_id}),
            params={},
            json=body,
            **kwargs,
        )

    def control(self, external_id: str, body: Any = None, **kwargs: Any) -> Any:
        """Demande la vérification de l'examen du candidat.

        Demande au certificateur de statuer sur le résultat de l'examen du candidat. Via OAuth2, cet appel nécessite le scope 'certificationFolder:write'.

        Endpoint: ``POST /api/certificationFolders/{externalId}/control``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationFolders/{externalId}/control".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def retake(self, external_id: str, body: Any = None, **kwargs: Any) -> Any:
        """Déclarer que le candidat est prêt à repasser l'examen.

        Déclarer que le candidat lié au dossier est prêt à repasser l'examen de certification. Via OAuth2, cet appel nécessite le scope 'certificationFolder:write'.

        Endpoint: ``POST /api/certificationFolders/{externalId}/retake``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationFolders/{externalId}/retake".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def fail(self, external_id: str, body: Any = None, **kwargs: Any) -> Any:
        """Déclarer que le candidat a échoué à l'examen.

        Déclarer que le candidat lié au dossier a échoué à l'examen de certification. Via OAuth2, cet appel nécessite le scope 'certificationFolder:write'.

        Endpoint: ``POST /api/certificationFolders/{externalId}/fail``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationFolders/{externalId}/fail".format(**{"externalId": external_id}),
            params={},
            json=body,
            **kwargs,
        )

    def success(self, external_id: str, body: Any = None, **kwargs: Any) -> Any:
        """Déclarer que le candidat a réussi l'examen.

        Déclarer que le candidat lié au dossier a réussi l'examen de certification. Via OAuth2, cet appel nécessite le scope 'certificationFolder:write'.

        Endpoint: ``POST /api/certificationFolders/{externalId}/success``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationFolders/{externalId}/success".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def abort(self, external_id: str, body: Any = None, **kwargs: Any) -> Any:
        """Déclarer que le candidat abandonne l'examen.

        Déclarer que le candidat lié au dossier a abandonné l'examen de certification. Via OAuth2, cet appel nécessite le scope 'certificationFolder:write'.

        Endpoint: ``POST /api/certificationFolders/{externalId}/abort``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationFolders/{externalId}/abort".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def get_app_api_certificationfolder_listallcertificationfoldersfile(
        self, external_id: str, jury_session_external_id: str | None = None, **kwargs: Any
    ) -> Any:
        """Lister des documents

        La liste retourne les documents attendus et déjà renseignés.

        Endpoint: ``GET /api/certificationFolders/{externalId}/files``
        """
        return self._client._request(
            method="GET",
            url="/api/certificationFolders/{externalId}/files".format(
                **{"externalId": external_id}
            ),
            params={
                k: v
                for k, v in {"jurySessionExternalId": jury_session_external_id}.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_certificationfolder_uploadfile(
        self, external_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Ajouter un document

        Ajouter un document a un dossier. Via OAuth2, cet appel nécessite le scope 'certificationFolder:write'.

        Endpoint: ``POST /api/certificationFolders/{externalId}/files``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationFolders/{externalId}/files".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def get_app_api_certificationfolder_downloadfile(
        self, external_id: str, certification_folder_file_id: str, **kwargs: Any
    ) -> Any:
        """Télécharger un document

        Télécharger le document d'un dossier de certification à l'aide de son externalId et de l'id du document.

        Endpoint: ``GET /api/certificationFolders/{externalId}/files/{certificationFolderFileId}``
        """
        return self._client._request(
            method="GET",
            url="/api/certificationFolders/{externalId}/files/{certificationFolderFileId}".format(
                **{
                    "externalId": external_id,
                    "certificationFolderFileId": certification_folder_file_id,
                }
            ),
            params={},
            **kwargs,
        )

    def get_app_api_certificationfoldergrade_show(
        self, external_id: str, grade_id: str, **kwargs: Any
    ) -> Any:
        """Récupérer une note

        Récupérer une note par l'externalId de la certification et de l'id de la note.

        Endpoint: ``GET /api/certificationFolders/{externalId}/grades/{gradeId}``
        """
        return self._client._request(
            method="GET",
            url="/api/certificationFolders/{externalId}/grades/{gradeId}".format(
                **{"externalId": external_id, "gradeId": grade_id}
            ),
            params={},
            **kwargs,
        )

    def put_app_api_certificationfoldergrade_update(
        self, external_id: str, grade_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Mettre à jour une note

        Mettre à jour une note.

        Endpoint: ``PUT /api/certificationFolders/{externalId}/grades/{gradeId}``
        """
        return self._client._request(
            method="PUT",
            url="/api/certificationFolders/{externalId}/grades/{gradeId}".format(
                **{"externalId": external_id, "gradeId": grade_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def delete_app_api_certificationfoldergrade_delete(
        self, external_id: str, grade_id: str, **kwargs: Any
    ) -> Any:
        """Supprimer une note

        Supprimer une note.

        Endpoint: ``DELETE /api/certificationFolders/{externalId}/grades/{gradeId}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/certificationFolders/{externalId}/grades/{gradeId}".format(
                **{"externalId": external_id, "gradeId": grade_id}
            ),
            params={},
            **kwargs,
        )

    def get_app_api_certificationfoldergrade_listbyentity(
        self,
        external_id: str,
        limit: str | None = None,
        page: str | None = None,
        sort: str | None = None,
        order: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister les notes sur un dossier de certification

        Récupére l'ensemble des notes d'un dossier de certification.

        Endpoint: ``GET /api/certificationFolders/{externalId}/grades``
        """
        return self._client._request(
            method="GET",
            url="/api/certificationFolders/{externalId}/grades".format(
                **{"externalId": external_id}
            ),
            params={
                k: v
                for k, v in {"limit": limit, "page": page, "sort": sort, "order": order}.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_certificationfoldergrade_create(
        self, external_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Créer une note

        Créer un nouvelle note lorsque le dossier de certification est à l'état 'Réussi'.

        Endpoint: ``POST /api/certificationFolders/{externalId}/grades``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationFolders/{externalId}/grades".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_certificationfoldergrade_batchupdate(
        self,
        external_id: str,
        jury_session_external_id: str | None = None,
        body: Any = None,
        **kwargs: Any,
    ) -> Any:
        """Affecter les notes

        Ajouter, modifier ou supprimer un ensemble de notes.

        Endpoint: ``POST /api/certificationFolders/{externalId}/grades/batchUpdate``
        """
        return self._client._request(
            method="POST",
            url="/api/certificationFolders/{externalId}/grades/batchUpdate".format(
                **{"externalId": external_id}
            ),
            params={
                k: v
                for k, v in {"jurySessionExternalId": jury_session_external_id}.items()
                if v is not None
            },
            json=body,
            **kwargs,
        )
