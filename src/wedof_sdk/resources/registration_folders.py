from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class RegistrationFoldersResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def post_app_api_registrationfolder_generateattendeemagiclink(
        self, external_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Générer un lien de connexion pour l'apprenant

        Génère un lien magique permettant à l'apprenant de se connecter directement à son espace sur le dossier indiqué. Réservé à l'organisme de formation propriétaire du dossier. Le lien retourné peut être transmis à l'apprenant par le canal de votre choix.

        Endpoint: ``POST /api/registrationFolders/{externalId}/generateAttendeeMagicLink``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders/{externalId}/generateAttendeeMagicLink".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def get_app_api_registrationfolder_show(self, external_id: str, **kwargs: Any) -> Any:
        """Récupérer un dossier

        Récupérer un dossier par son externalId. Via OAuth2, cet appel nécessite le scope 'registrationfolder:read'.

        Endpoint: ``GET /api/registrationFolders/{externalId}``
        """
        return self._client._request(
            method="GET",
            url="/api/registrationFolders/{externalId}".format(**{"externalId": external_id}),
            params={},
            **kwargs,
        )

    def put_app_api_registrationfolder_update(
        self, external_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Mettre à jour un dossier

        Mettre à jour le contenu du dossier, description, tarif, dates de session... d'un dossier dans l'état 'À traiter'. Via OAuth2, cet appel nécessite le scope 'registrationfolder:write'.

        Endpoint: ``PUT /api/registrationFolders/{externalId}``
        """
        return self._client._request(
            method="PUT",
            url="/api/registrationFolders/{externalId}".format(**{"externalId": external_id}),
            params={},
            json=body,
            **kwargs,
        )

    def delete_app_api_registrationfolder_delete(self, external_id: str, **kwargs: Any) -> Any:
        """Supprimer un dossier

        Supprime un dossier de formation si le type le permet et s'il n'a pas de dossier de certification associé.

        Endpoint: ``DELETE /api/registrationFolders/{externalId}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/registrationFolders/{externalId}".format(**{"externalId": external_id}),
            params={},
            **kwargs,
        )

    def get_app_api_registrationfolder_list(
        self,
        order: Any | None = None,
        proposal_code: str | None = None,
        siret: str | None = None,
        organism_type: str | None = None,
        type: str | None = None,
        state: str | None = None,
        billing_state: str | None = None,
        control_state: str | None = None,
        cancellation_risk: str | None = None,
        certification_folder_state: str | None = None,
        certif_info: str | None = None,
        session_id: str | None = None,
        training_action_id: str | None = None,
        training_id: str | None = None,
        access_modality: str | None = None,
        message_state: str | None = None,
        message_template: str | None = None,
        completion_rate: str | None = None,
        days_since_last_updated_completion_rate: str | None = None,
        format: str | None = None,
        csv_columns: str | None = None,
        filter_on_state_date: str | None = None,
        period: str | None = None,
        since: str | None = None,
        until: str | None = None,
        tags: str | None = None,
        tags_excluded: str | None = None,
        metadata: str | None = None,
        metadata_excluded: str | None = None,
        query: str | None = None,
        sort: str | None = None,
        column_id: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister tous les dossiers  pour l'organisme de l'utilisateur courant

        Récupère l'ensemble des dossiers de l'organisme de l'utilisateur connecté. NOTA : les paramètres sont cumulatifs et deux paramètres incompatibles renverront un résultat vide. Via OAuth2, cet appel nécessite le scope 'registrationfolder:read'.

        Endpoint: ``GET /api/registrationFolders``
        """
        return self._client._request(
            method="GET",
            url="/api/registrationFolders",
            params={
                k: v
                for k, v in {
                    "order": order,
                    "proposalCode": proposal_code,
                    "siret": siret,
                    "organismType": organism_type,
                    "type": type,
                    "state": state,
                    "billingState": billing_state,
                    "controlState": control_state,
                    "cancellationRisk": cancellation_risk,
                    "certificationFolderState": certification_folder_state,
                    "certifInfo": certif_info,
                    "sessionId": session_id,
                    "trainingActionId": training_action_id,
                    "trainingId": training_id,
                    "accessModality": access_modality,
                    "messageState": message_state,
                    "messageTemplate": message_template,
                    "completionRate": completion_rate,
                    "daysSinceLastUpdatedCompletionRate": days_since_last_updated_completion_rate,
                    "format": format,
                    "csvColumns": csv_columns,
                    "filterOnStateDate": filter_on_state_date,
                    "period": period,
                    "since": since,
                    "until": until,
                    "tags": tags,
                    "tagsExcluded": tags_excluded,
                    "metadata": metadata,
                    "metadataExcluded": metadata_excluded,
                    "query": query,
                    "sort": sort,
                    "columnId": column_id,
                    "limit": limit,
                    "page": page,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_registrationfolder_create(self, body: Any = None, **kwargs: Any) -> Any:
        """Créer un nouveau dossier hors CPF

        Créer un nouveau dossier. Via OAuth2, cet appel nécessite le scope 'registrationfolder:write'

        Endpoint: ``POST /api/registrationFolders``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders",
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_registrationfolder_validate(
        self, external_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Passer à l'état 'validé'

        Passer à l'état 'validé' s'il est dans l'état 'À traiter' ou 'validé (en cours d'instruction France Travail)'. Via OAuth2, cet appel nécessite le scope 'registrationfolder:write'.

        Endpoint: ``POST /api/registrationFolders/{externalId}/validate``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders/{externalId}/validate".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_registrationfolder_reject(self, external_id: str, **kwargs: Any) -> Any:
        """Passer à l'état 'annulé sans suite'

        Passer à l'état 'annulé sans suite' s'il est dans l'état 'validé'. Via OAuth2, cet appel nécessite le scope 'registrationfolder:write'.

        Endpoint: ``POST /api/registrationFolders/{externalId}/reject``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders/{externalId}/reject".format(
                **{"externalId": external_id}
            ),
            params={},
            **kwargs,
        )

    def post_app_api_registrationfolder_attendeerefuse(
        self, external_id: str, **kwargs: Any
    ) -> Any:
        """Passer à l'état 'refus titulaire'

        Passer à l'état 'refus titulaire' s'il est dans l'état 'validé'. Via OAuth2, cet appel nécessite le scope 'registrationfolder:write'.

        Endpoint: ``POST /api/registrationFolders/{externalId}/attendeeRefuse``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders/{externalId}/attendeeRefuse".format(
                **{"externalId": external_id}
            ),
            params={},
            **kwargs,
        )

    def post_app_api_registrationfolder_wait(self, external_id: str, **kwargs: Any) -> Any:
        """Passer à l'état 'validé (en cours d'instruction France Travail)'

        Passer à l'état 'validé (en cours d'instruction France Travail)' s'il est dans l'état 'validé'. Via OAuth2, cet appel nécessite le scope 'registrationfolder:write'.

        Endpoint: ``POST /api/registrationFolders/{externalId}/wait``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders/{externalId}/wait".format(**{"externalId": external_id}),
            params={},
            **kwargs,
        )

    def post_app_api_registrationfolder_accept(self, external_id: str, **kwargs: Any) -> Any:
        """Passer à l'état 'accepté'

        Passer à l'état 'accepté' s'il est dans l'état 'validé' ou 'validé (en cours d'instruction France Travail)'. Via OAuth2, cet appel nécessite le scope 'registrationfolder:write'.

        Endpoint: ``POST /api/registrationFolders/{externalId}/accept``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders/{externalId}/accept".format(
                **{"externalId": external_id}
            ),
            params={},
            **kwargs,
        )

    def post_app_api_registrationfolder_intraining(
        self, external_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Passer à l'état 'en formation'.

        Passer à l'état 'en formation' s'il est dans l'état 'accepté'. Via OAuth2, cet appel nécessite le scope 'registrationfolder:write'.

        Endpoint: ``POST /api/registrationFolders/{externalId}/inTraining``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders/{externalId}/inTraining".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_registrationfolder_terminate(
        self, external_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Passer à l'état 'sortie de formation'.

        Passer à l'état 'sortie de formation' s'il est dans l'état 'en formation'. Via OAuth2, cet appel nécessite le scope 'registrationfolder:write'. Attention, dans le cas des dossiers CPF : ce endpoint est là pour des raisons historiques et pour maintenir la compatibilité ascendante avec l'ancien fonctionnement de EDOF ; il est maintenant facultatif, vous pouvez appeler directement le endpoint serviceDone ; si des données sont fournies, elles seront stockées sur le dossier mais ne seront pas envoyées à EDOF.

        Endpoint: ``POST /api/registrationFolders/{externalId}/terminate``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders/{externalId}/terminate".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_registrationfolder_servicedone(
        self, external_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Passer à l'état 'service fait déclaré'.

        Passer à l'état 'service fait déclaré' s'il est dans l'état 'sortie de formation' ou dans l'état 'en formation'. Si depuis l'état 'en formation', le passage à l'état intermédiaire 'sortie de formation' se fera automatiquement. Via OAuth2, cet appel nécessite le scope 'registrationfolder:write'.

        Endpoint: ``POST /api/registrationFolders/{externalId}/serviceDone``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders/{externalId}/serviceDone".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_registrationfolder_refuse(
        self, external_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Passer à l'état 'refusé'.

        Passer à l'état 'refusé' s'il est dans l'état 'À traiter'. Via OAuth2, cet appel nécessite le scope 'registrationfolder:write'.

        Endpoint: ``POST /api/registrationFolders/{externalId}/refuse``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders/{externalId}/refuse".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_registrationfolder_cancel(
        self, external_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Passer à l'état 'annulé'.

        Passer à l'état 'annulé' s'il est dans l'état 'accepté' ou 'validé'. Via OAuth2, cet appel nécessite le scope 'registrationfolder:write'.

        Endpoint: ``POST /api/registrationFolders/{externalId}/cancel``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders/{externalId}/cancel".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_registrationfolder_attendeecancel(
        self, external_id: str, **kwargs: Any
    ) -> Any:
        """Passer à l'état 'annulé par l'apprenant'.

        Passer à l'état 'annulé par l'apprenant' s'il est dans l'état 'accepté'. Via OAuth2, cet appel nécessite le scope 'registrationfolder:write'.

        Endpoint: ``POST /api/registrationFolders/{externalId}/attendeeCancel``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders/{externalId}/attendeeCancel".format(
                **{"externalId": external_id}
            ),
            params={},
            **kwargs,
        )

    def post_app_api_registrationfolder_billing(
        self, external_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Facturer le dossier

        Facture le dossier 'à facturer' ('billingState' à 'toBill'). Via OAuth2, cet appel nécessite le scope 'registrationfolder:write'.

        Endpoint: ``POST /api/registrationFolders/{externalId}/billing``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders/{externalId}/billing".format(
                **{"externalId": external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_registrationfolder_paid(self, external_id: str, **kwargs: Any) -> Any:
        """Marquer le dossier comme payé (uniquement pour les dossiers hors CPF).

        Marquer le dossier (hors CPF) comme payé. Via OAuth2, cet appel nécessite le scope 'registrationfolder:write'.

        Endpoint: ``POST /api/registrationFolders/{externalId}/paid``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders/{externalId}/paid".format(**{"externalId": external_id}),
            params={},
            **kwargs,
        )

    def get_app_api_registrationfolder_getsessionmindates_1(self, **kwargs: Any) -> Any:
        """Récupérer les dates minimales de début de session.

        Récupérer les dates minimales de début de session en vue de valider un dossier - règle des 11 jours ouvrés pour l'apprenant pour accepter un dossier.

        Endpoint: ``GET /api/registrationFolders/utils/sessionMinDates``
        """
        return self._client._request(
            method="GET",
            url="/api/registrationFolders/utils/sessionMinDates",
            params={},
            **kwargs,
        )

    def post_app_api_registrationfolder_refreshasync(self, body: Any = None, **kwargs: Any) -> Any:
        """Demander le rafraichissement d'un ou plusieurs dossiers de formation.

        Demande le rafraichissement d'un ou plusieurs dossiers de formation s'il est dans l'état non final. Via OAuth2, cet appel nécessite le scope 'registrationfolder:write'.

        Endpoint: ``POST /api/registrationFolders/refreshAsync``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders/refreshAsync",
            params={},
            json=body,
            **kwargs,
        )

    def get_app_api_registrationfolder_listallregistrationfoldersfile(
        self, external_id: str, **kwargs: Any
    ) -> Any:
        """Lister des documents

        La liste retourne les documents attendus et déjà renseignés.

        Endpoint: ``GET /api/registrationFolders/{externalId}/files``
        """
        return self._client._request(
            method="GET",
            url="/api/registrationFolders/{externalId}/files".format(**{"externalId": external_id}),
            params={},
            **kwargs,
        )

    def post_app_api_registrationfolder_uploadfile(
        self, external_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Ajouter un document

        Ajouter un document a un dossier. Via OAuth2, cet appel nécessite le scope 'registrationFolder:write'.

        Endpoint: ``POST /api/registrationFolders/{externalId}/files``
        """
        return self._client._request(
            method="POST",
            url="/api/registrationFolders/{externalId}/files".format(**{"externalId": external_id}),
            params={},
            json=body,
            **kwargs,
        )

    def get_app_api_registrationfolder_downloadfile(
        self, external_id: str, registration_folder_file_id: str, **kwargs: Any
    ) -> Any:
        """Télécharger un document

        Télécharger le document d'un dossier de formation à l'aide de son externalId et de l'id du document.

        Endpoint: ``GET /api/registrationFolders/{externalId}/files/{registrationFolderFileId}``
        """
        return self._client._request(
            method="GET",
            url="/api/registrationFolders/{externalId}/files/{registrationFolderFileId}".format(
                **{
                    "externalId": external_id,
                    "registrationFolderFileId": registration_folder_file_id,
                }
            ),
            params={},
            **kwargs,
        )
