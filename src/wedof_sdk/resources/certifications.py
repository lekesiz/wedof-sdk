from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class CertificationsResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_certification_list(
        self,
        organism_type: Any | None = None,
        order: Any | None = None,
        siret: str | None = None,
        query: str | None = None,
        enabled: str | None = None,
        certif_info: str | None = None,
        type: str | None = None,
        certification_partner_habilitation: str | None = None,
        certification_partner_state: str | None = None,
        sort: str | None = None,
        certifier_customer: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister toutes les certifications pour l'organisme de l'utilisateur courant

        Récupère l'ensemble des certifications de l'organisme de l'utilisateur connecté. NOTA : les paramètres sont cumulatifs et deux paramètres incompatibles renverront un résultat vide. Via OAuth2, cet appel nécessite le scope 'certification:read'.

        Endpoint: ``GET /api/certifications``
        """
        return self._client._request(
            method="GET",
            url="/api/certifications",
            params={
                k: v
                for k, v in {
                    "organismType": organism_type,
                    "order": order,
                    "siret": siret,
                    "query": query,
                    "enabled": enabled,
                    "certifInfo": certif_info,
                    "type": type,
                    "certificationPartnerHabilitation": certification_partner_habilitation,
                    "certificationPartnerState": certification_partner_state,
                    "sort": sort,
                    "certifierCustomer": certifier_customer,
                    "limit": limit,
                    "page": page,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def get_app_api_certification_show(
        self, certif_info: str, refresh: str | None = None, **kwargs: Any
    ) -> Any:
        """Récupérer une certification

        Récupérer une certification par son numéro 'Certif Info'. Via OAuth2, cet appel nécessite le scope 'certification:read'.

        Endpoint: ``GET /api/certifications/{certifInfo}``
        """
        return self._client._request(
            method="GET",
            url="/api/certifications/{certifInfo}".format(**{"certifInfo": certif_info}),
            params={k: v for k, v in {"refresh": refresh}.items() if v is not None},
            **kwargs,
        )

    def get_app_api_certification_listcertifinfosbytypeandcode(
        self, type: str, code: int, enabled: str | None = None, **kwargs: Any
    ) -> Any:
        """Lister les 'certifInfo' correspondant à l'externalId constitué du couple type+code

        Récupère la liste des 'certifInfo' des certifications pour le type et le code données (le plus souvent, un seul certiInfo sera renvoyé, mais dans de rares cas il y en a plusieurs). Via OAuth2, cet appel nécessite le scope 'certification:read'.

        Endpoint: ``GET /api/certifications/certifInfos/{type}{code}``
        """
        return self._client._request(
            method="GET",
            url="/api/certifications/certifInfos/{type}{code}".format(
                **{"type": type, "code": code}
            ),
            params={k: v for k, v in {"enabled": enabled}.items() if v is not None},
            **kwargs,
        )

    def get_app_api_certification_downloadfile(
        self, id: str, certification_file_id: str, **kwargs: Any
    ) -> Any:
        """Télécharger un document

        Télécharger le document d'une certification à l'aide de son id et de l'id du document.

        Endpoint: ``GET /api/certifications/{id}/files/{certificationFileId}``
        """
        return self._client._request(
            method="GET",
            url="/api/certifications/{id}/files/{certificationFileId}".format(
                **{"id": id, "certificationFileId": certification_file_id}
            ),
            params={},
            **kwargs,
        )

    def get_app_api_certification_detailsoncertificationpartner(
        self,
        certif_info: str,
        certifier_access_state: str | None = None,
        connection_issue: str | None = None,
        compliance: str | None = None,
        state: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        sort: str | None = None,
        order: str | None = None,
        format: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister toutes les statistiques des partenaires de certification

        Récupère l'ensemble des statistiques des partenaires de certification de l'organisme de l'utilisateur connecté. NOTA : les paramètres sont cumulatifs et deux paramètres incompatibles renverront un résultat vide.

        Endpoint: ``GET /api/certifications/{certifInfo}/partners/details``
        """
        return self._client._request(
            method="GET",
            url="/api/certifications/{certifInfo}/partners/details".format(
                **{"certifInfo": certif_info}
            ),
            params={
                k: v
                for k, v in {
                    "certifierAccessState": certifier_access_state,
                    "connectionIssue": connection_issue,
                    "compliance": compliance,
                    "state": state,
                    "limit": limit,
                    "page": page,
                    "sort": sort,
                    "order": order,
                    "format": format,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def get_app_api_certificationpartneraudit_show(
        self, id: str, certif_info: str, siret: str, **kwargs: Any
    ) -> Any:
        """Récupérer un audit sur un partenariat via son id

        Récupérer un audit sur un partenariat via son id associé au certifInfo de la certification et du siret du partenaire.

        Endpoint: ``GET /api/certifications/{certifInfo}/partners/{siret}/audits/{id}``
        """
        return self._client._request(
            method="GET",
            url="/api/certifications/{certifInfo}/partners/{siret}/audits/{id}".format(
                **{"id": id, "certifInfo": certif_info, "siret": siret}
            ),
            params={},
            **kwargs,
        )

    def put_app_api_certificationpartneraudit_retryaudit(
        self, certif_info: str, siret: str, id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Relancer un audit d'un partenariat de certification

        Relancer l'audit d'un partenariat de certification si il a échoué. Via OAuth2, cet appel nécessite le scope 'certification:read'

        Endpoint: ``PUT /api/certifications/{certifInfo}/partners/{siret}/audits/{id}``
        """
        return self._client._request(
            method="PUT",
            url="/api/certifications/{certifInfo}/partners/{siret}/audits/{id}".format(
                **{"certifInfo": certif_info, "siret": siret, "id": id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def get_app_api_certificationpartneraudit_list(
        self,
        certif_info: str,
        siret: str,
        limit: str | None = None,
        state: str | None = None,
        page: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister les audits sur un partenariat

        Récupére l'ensemble des audits d'un partenariat de certification.

        Endpoint: ``GET /api/certifications/{certifInfo}/partners/{siret}/audits``
        """
        return self._client._request(
            method="GET",
            url="/api/certifications/{certifInfo}/partners/{siret}/audits".format(
                **{"certifInfo": certif_info, "siret": siret}
            ),
            params={
                k: v
                for k, v in {"limit": limit, "state": state, "page": page}.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_certificationpartneraudit_create(
        self, certif_info: str, siret: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Créer un audit sur un partenariat de certification

        Créer un audit sur un partenariat de certification. Via OAuth2, cet appel nécessite le scope 'certification:read'

        Endpoint: ``POST /api/certifications/{certifInfo}/partners/{siret}/audits``
        """
        return self._client._request(
            method="POST",
            url="/api/certifications/{certifInfo}/partners/{siret}/audits".format(
                **{"certifInfo": certif_info, "siret": siret}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_certificationpartneraudit_createonpartners(
        self, certif_info: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Générer un audit général sur les partenaires d'une certification

        Générer et clôturer un audit pour chacun des partenariats (actifs) de certification. Il est possible de mettre à jour la conformité du partenaire et suspendre le partenariat en cas de non-conformité. Via OAuth2, cet appel nécessite le scope 'certification:read'

        Endpoint: ``POST /api/certifications/{certifInfo}/partners/audits``
        """
        return self._client._request(
            method="POST",
            url="/api/certifications/{certifInfo}/partners/audits".format(
                **{"certifInfo": certif_info}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_certificationpartneraudit_generatereport(
        self, certif_info: str, siret: str, id: str, **kwargs: Any
    ) -> Any:
        """Générer le rapport d'audit du partenariat de certification

        Générer le rapport d'audit du partenariat de certification. Via OAuth2, cet appel nécessite le scope 'certification:read'

        Endpoint: ``POST /api/certifications/{certifInfo}/partners/{siret}/audits/{id}/generateReport``
        """
        return self._client._request(
            method="POST",
            url="/api/certifications/{certifInfo}/partners/{siret}/audits/{id}/generateReport".format(
                **{"certifInfo": certif_info, "siret": siret, "id": id}
            ),
            params={},
            **kwargs,
        )

    def post_app_api_certificationpartneraudit_complete(
        self, certif_info: str, siret: str, id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Finaliser le rapport d'audit du partenariat de certification

        Finaliser le rapport d'audit du partenariat de certification. Via OAuth2, cet appel nécessite le scope 'certification:read'

        Endpoint: ``POST /api/certifications/{certifInfo}/partners/{siret}/audits/{id}/complete``
        """
        return self._client._request(
            method="POST",
            url="/api/certifications/{certifInfo}/partners/{siret}/audits/{id}/complete".format(
                **{"certifInfo": certif_info, "siret": siret, "id": id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def get_app_api_certificationpartneraudit_downloadfile(
        self, id: str, id_file: str, certif_info: str, siret: str, **kwargs: Any
    ) -> Any:
        """Télécharger le rapport d'audit d'un partenariat de certification

        Télécharger le rapport d'audit du partenaire via l'id de l'audit et de l'id du document.

        Endpoint: ``GET /api/certifications/{certifInfo}/partners/{siret}/audits/{id}/files/{idFile}``
        """
        return self._client._request(
            method="GET",
            url="/api/certifications/{certifInfo}/partners/{siret}/audits/{id}/files/{idFile}".format(
                **{"id": id, "idFile": id_file, "certifInfo": certif_info, "siret": siret}
            ),
            params={},
            **kwargs,
        )

    def get_app_api_certificationpartneraudit_exportauditsresults(
        self, certif_info: str, template_id: str, **kwargs: Any
    ) -> Any:
        """Lister les derniers résultats d'un modèle d'audits sur une certification

        Récupère les derniers résultats d'audits à partir d'un modèle d'audit d'une certification.

        Endpoint: ``GET /api/certifications/{certifInfo}/partners/audits/{templateId}/report``
        """
        return self._client._request(
            method="GET",
            url="/api/certifications/{certifInfo}/partners/audits/{templateId}/report".format(
                **{"certifInfo": certif_info, "templateId": template_id}
            ),
            params={},
            **kwargs,
        )

    def get_app_api_certificationpartner_show(
        self, certif_info: str, siret: str, **kwargs: Any
    ) -> Any:
        """Récupérer un partenariat

        Récupérer un partenariat par le certifInfo de la certification et du siret du partenaire.

        Endpoint: ``GET /api/certifications/{certifInfo}/partners/{siret}``
        """
        return self._client._request(
            method="GET",
            url="/api/certifications/{certifInfo}/partners/{siret}".format(
                **{"certifInfo": certif_info, "siret": siret}
            ),
            params={},
            **kwargs,
        )

    def put_app_api_certificationpartner_update(
        self, certif_info: str, siret: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Mettre à jour un partenariat

        Mettre à jour un partenariat.

        Endpoint: ``PUT /api/certifications/{certifInfo}/partners/{siret}``
        """
        return self._client._request(
            method="PUT",
            url="/api/certifications/{certifInfo}/partners/{siret}".format(
                **{"certifInfo": certif_info, "siret": siret}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def delete_app_api_certificationpartner_delete(
        self, certif_info: str, siret: str, **kwargs: Any
    ) -> Any:
        """Supprimer un partenariat

        Supprimer un partenariat à l'état Demande à compléter.

        Endpoint: ``DELETE /api/certifications/{certifInfo}/partners/{siret}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/certifications/{certifInfo}/partners/{siret}".format(
                **{"certifInfo": certif_info, "siret": siret}
            ),
            params={},
            **kwargs,
        )

    def get_app_api_certificationpartner_list(
        self,
        certif_info: str,
        certifier_access_state: str | None = None,
        connection_issue: str | None = None,
        compliance: str | None = None,
        state: str | None = None,
        certifier: str | None = None,
        metadata: str | None = None,
        query: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        sort: str | None = None,
        order: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister les partenariats sur une certification

        Récupére l'ensemble des partenariats d'une certification.

        Endpoint: ``GET /api/certifications/{certifInfo}/partners``
        """
        return self._client._request(
            method="GET",
            url="/api/certifications/{certifInfo}/partners".format(**{"certifInfo": certif_info}),
            params={
                k: v
                for k, v in {
                    "certifierAccessState": certifier_access_state,
                    "connectionIssue": connection_issue,
                    "compliance": compliance,
                    "state": state,
                    "certifier": certifier,
                    "metadata": metadata,
                    "query": query,
                    "limit": limit,
                    "page": page,
                    "sort": sort,
                    "order": order,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_certificationpartner_create(self, siret: str, **kwargs: Any) -> Any:
        """Créer un partenariat

        Créer un nouveau partenariat.

        Endpoint: ``POST /api/certifications/partners/{siret}``
        """
        return self._client._request(
            method="POST",
            url="/api/certifications/partners/{siret}".format(**{"siret": siret}),
            params={},
            **kwargs,
        )

    def post_app_api_certificationpartner_reinitialize(
        self, certif_info: str, siret: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Réinitialiser les données du partenariat dans l'état Demande en traitement(processing)

        Réinitialiser les données du partenariat qui est dans l'état Demande en traitement(processing).

        Endpoint: ``POST /api/certifications/{certifInfo}/partners/{siret}/reinitialize``
        """
        return self._client._request(
            method="POST",
            url="/api/certifications/{certifInfo}/partners/{siret}/reinitialize".format(
                **{"certifInfo": certif_info, "siret": siret}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def get_app_api_certificationpartner_details(
        self, certif_info: str, siret: str, **kwargs: Any
    ) -> Any:
        """Lister les statistiques d'un partenariat sur une certification

        Récupére les statistiques d'un partenariat d'une certification.

        Endpoint: ``GET /api/certifications/{certifInfo}/partners/{siret}/details``
        """
        return self._client._request(
            method="GET",
            url="/api/certifications/{certifInfo}/partners/{siret}/details".format(
                **{"certifInfo": certif_info, "siret": siret}
            ),
            params={},
            **kwargs,
        )

    def get_app_api_certificationpartnerwatchlink_show(
        self, certif_info: str, siret: str, id: int, **kwargs: Any
    ) -> Any:
        """Récupérer un lien de surveillance pour une offre

        Récupérer un lien de surveillance pour une offre. Via OAuth2, cet appel nécessite le scope 'certification:read'

        Endpoint: ``GET /api/certifications/{certifInfo}/partners/{siret}/watchLinks/{id}``
        """
        return self._client._request(
            method="GET",
            url="/api/certifications/{certifInfo}/partners/{siret}/watchLinks/{id}".format(
                **{"certifInfo": certif_info, "siret": siret, "id": id}
            ),
            params={},
            **kwargs,
        )

    def post_app_api_certificationpartnerwatchlink_update(
        self, certif_info: str, siret: str, id: int, body: Any = None, **kwargs: Any
    ) -> Any:
        """Mettre à jour la surveillance d'une offre de formation d'un partenaire de certification

        Mettre à jour le commentaire et/ou la conformité d'une surveillance pour une offre de formation d'un partenaire de certification. Via OAuth2, cet appel nécessite le scope 'certification:read'

        Endpoint: ``POST /api/certifications/{certifInfo}/partners/{siret}/watchLinks/{id}``
        """
        return self._client._request(
            method="POST",
            url="/api/certifications/{certifInfo}/partners/{siret}/watchLinks/{id}".format(
                **{"certifInfo": certif_info, "siret": siret, "id": id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def delete_app_api_certificationpartnerwatchlink_delete(
        self, certif_info: str, siret: str, id: int, **kwargs: Any
    ) -> Any:
        """Supprimer un lien de surveillance pour une offre de formation

        Supprimer un lien de surveillance pour une offre de formation d'un partenaire de certification. Via OAuth2, cet appel nécessite le scope 'certification:read'

        Endpoint: ``DELETE /api/certifications/{certifInfo}/partners/{siret}/watchLinks/{id}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/certifications/{certifInfo}/partners/{siret}/watchLinks/{id}".format(
                **{"certifInfo": certif_info, "siret": siret, "id": id}
            ),
            params={},
            **kwargs,
        )

    def post_app_api_certificationpartnerwatchlink_create(
        self, certif_info: str, siret: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Créer une surveillance pour une offre de formation d'un partenaire de certification

        Créer une surveillance pour une offre de formation d'un partenaire de certification. Via OAuth2, cet appel nécessite le scope 'certification:read'

        Endpoint: ``POST /api/certifications/{certifInfo}/partners/{siret}/watchLinks``
        """
        return self._client._request(
            method="POST",
            url="/api/certifications/{certifInfo}/partners/{siret}/watchLinks".format(
                **{"certifInfo": certif_info, "siret": siret}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_certificationpartnerwatchlink_force(
        self, certif_info: str, siret: str, id: int, **kwargs: Any
    ) -> Any:
        """Forcer la surveillance d'un lien pour une offre de formation

        Forcer la surveillance immédiate d'un lien d'une offre en modifiant son état pour le passer à 'pendingComputation'. Via OAuth2, cet appel nécessite le scope 'certification:read'

        Endpoint: ``POST /api/certifications/{certifInfo}/partners/{siret}/watchLinks/{id}/force``
        """
        return self._client._request(
            method="POST",
            url="/api/certifications/{certifInfo}/partners/{siret}/watchLinks/{id}/force".format(
                **{"certifInfo": certif_info, "siret": siret, "id": id}
            ),
            params={},
            **kwargs,
        )
