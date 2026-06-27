from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class OrganismsResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_my_organism(self, **kwargs: Any) -> Any:
        """Récupérer l'organisme courant

        Récupérer l'organisme associé à l'utilisateur courant. Via OAuth2, cet appel nécessite le scope 'user:read'.

        Endpoint: ``GET /api/organisms/me``
        """
        return self._client._request(
            method="GET",
            url="/api/organisms/me",
            params={},
            **kwargs,
        )

    def get_organism_show(self, siret: str, **kwargs: Any) -> Any:
        """Récupérer un organisme

        Récupérer un organisme par son siret.

        Endpoint: ``GET /api/organisms/{siret}``
        """
        return self._client._request(
            method="GET",
            url="/api/organisms/{siret}".format(**{"siret": siret}),
            params={},
            **kwargs,
        )

    def put_organism_update(self, siret: str, body: Any = None, **kwargs: Any) -> Any:
        """Mettre à jour un organisme

        Mettre à jour un organisme. Via OAuth2, cet appel nécessite le scope 'organism:write'.

        Endpoint: ``PUT /api/organisms/{siret}``
        """
        return self._client._request(
            method="PUT",
            url="/api/organisms/{siret}".format(**{"siret": siret}),
            params={},
            json=body,
            **kwargs,
        )

    def get_app_api_organism_list(
        self,
        organism_type: str | None = None,
        external_id: str | None = None,
        certif_info: str | None = None,
        reseller: str | None = None,
        is_training_organism: str | None = None,
        is_certifier_organism: str | None = None,
        query: str | None = None,
        sort: str | None = None,
        order: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister les organismes selon des critères

        Récupère l'ensemble des organismes en fonction des critères. Via OAuth2, cet appel nécessite le scope 'organism:read'.

        Endpoint: ``GET /api/organisms``
        """
        return self._client._request(
            method="GET",
            url="/api/organisms",
            params={
                k: v
                for k, v in {
                    "organismType": organism_type,
                    "externalId": external_id,
                    "certifInfo": certif_info,
                    "reseller": reseller,
                    "isTrainingOrganism": is_training_organism,
                    "isCertifierOrganism": is_certifier_organism,
                    "query": query,
                    "sort": sort,
                    "order": order,
                    "limit": limit,
                    "page": page,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def get_app_api_organism_listsubcontractors(
        self,
        siret: str,
        query: str | None = None,
        cpf_status_state: str | None = None,
        years: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        sort: str | None = None,
        order: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister les sous-traitants

        Liste paginée des sous-traitants déclarés de l'organisme (SIRET, nom, statut de référencement Mon Compte Formation).

        Endpoint: ``GET /api/organisms/{siret}/subcontractors``
        """
        return self._client._request(
            method="GET",
            url="/api/organisms/{siret}/subcontractors".format(**{"siret": siret}),
            params={
                k: v
                for k, v in {
                    "query": query,
                    "cpfStatusState": cpf_status_state,
                    "years": years,
                    "limit": limit,
                    "page": page,
                    "sort": sort,
                    "order": order,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_organism_addsubcontractors(
        self, siret: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Ajouter un ou plusieurs sous-traitants

        Ajoute un sous-traitant par SIRET (`siret`) ou plusieurs (`sirets`, max 100). Un SIRET inconnu de Wedof est créé depuis SIRENE ; le statut de référencement Mon Compte Formation est récupéré si l'organisme courant dispose d'une connexion EDOF active. Les années d'activité (`years`) sont appliquées à tous les SIRET ajoutés ; en l'absence de `years`, l'année courante est utilisée par défaut. Retourne `{ created: [...], errors: { siret: message } }`.

        Endpoint: ``POST /api/organisms/{siret}/subcontractors``
        """
        return self._client._request(
            method="POST",
            url="/api/organisms/{siret}/subcontractors".format(**{"siret": siret}),
            params={},
            json=body,
            **kwargs,
        )

    def get_app_api_organism_exportsubcontractors(
        self, siret: str, year: str | None = None, **kwargs: Any
    ) -> Any:
        """Exporter les sous-traitants au format CSV

        Exporte les sous-traitants déclarés de l'organisme (SIRET, raison sociale, numéro de déclaration d'activité) au format CSV, conforme au modèle de déclaration EDOF. Le paramètre year restreint l'export aux sous-traitants actifs sur l'année donnée.

        Endpoint: ``GET /api/organisms/{siret}/subcontractors/export``
        """
        return self._client._request(
            method="GET",
            url="/api/organisms/{siret}/subcontractors/export".format(**{"siret": siret}),
            params={k: v for k, v in {"year": year}.items() if v is not None},
            **kwargs,
        )

    def get_app_api_organism_getsubcontractor(
        self, siret: str, subcontractor_siret: str, **kwargs: Any
    ) -> Any:
        """Récupérer un sous-traitant

        Retourne un sous-traitant de la liste de l'organisme par son SIRET, ou 404 s'il n'y figure pas.

        Endpoint: ``GET /api/organisms/{siret}/subcontractors/{subcontractorSiret}``
        """
        return self._client._request(
            method="GET",
            url="/api/organisms/{siret}/subcontractors/{subcontractorSiret}".format(
                **{"siret": siret, "subcontractorSiret": subcontractor_siret}
            ),
            params={},
            **kwargs,
        )

    def delete_app_api_organism_removesubcontractor(
        self, siret: str, subcontractor_siret: str, **kwargs: Any
    ) -> Any:
        """Retirer un sous-traitant

        Retire un sous-traitant de la liste de l'organisme. Impossible tant qu'il a au moins une année d'activité.

        Endpoint: ``DELETE /api/organisms/{siret}/subcontractors/{subcontractorSiret}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/organisms/{siret}/subcontractors/{subcontractorSiret}".format(
                **{"siret": siret, "subcontractorSiret": subcontractor_siret}
            ),
            params={},
            **kwargs,
        )

    def put_app_api_organism_setsubcontractoryearactive(
        self, siret: str, subcontractor_siret: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Ajouter ou retirer une année d'activité d'un sous-traitant

        Gère manuellement les années d'activité d'un sous-traitant : `active=true` ajoute l'année, `active=false` la retire.

        Endpoint: ``PUT /api/organisms/{siret}/subcontractors/{subcontractorSiret}/years``
        """
        return self._client._request(
            method="PUT",
            url="/api/organisms/{siret}/subcontractors/{subcontractorSiret}/years".format(
                **{"siret": siret, "subcontractorSiret": subcontractor_siret}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_organism_exportcpfcatalogxml(self, siret: str, **kwargs: Any) -> Any:
        """Exporter votre catalogue EDOF au format XML Lhéo

        Exporter votre catalogue EDOF publié actuel au format XML Lhéo. Cette opération est asynchrone et elle peut être longue, surtout si le catalogue est volumineux. Vous recevrez le fichier et un rapport par email et un webhook est levé.

        Endpoint: ``POST /api/organisms/{siret}/exportCpfCatalogXml``
        """
        return self._client._request(
            method="POST",
            url="/api/organisms/{siret}/exportCpfCatalogXml".format(**{"siret": siret}),
            params={},
            **kwargs,
        )

    def post_app_api_organism_importcpfcatalogxml(
        self, siret: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Importer votre catalogue EDOF au format XML Lhéo

        Fournissez un fichier XML au format Lhéo EDOF encodé en ISO-8859-1. Le nom du fichier doit être au format suivant [SIRET]_[nomfichier].xml et [nomfichier] ne doit pas contenir de point. Votre fichier ne doit pas dépasser 100 Mo. Vous recevrez un rapport par email et webhook.

        Endpoint: ``POST /api/organisms/{siret}/importCpfCatalogXml``
        """
        return self._client._request(
            method="POST",
            url="/api/organisms/{siret}/importCpfCatalogXml".format(**{"siret": siret}),
            params={},
            json=body,
            **kwargs,
        )

    def get_app_api_organism_cpfcataloguploadstatus(self, siret: str, **kwargs: Any) -> Any:
        """Récupérer le statut de l'import du catalogue EDOF

        Récupère le statut et le rapport d'import XML de votre catalogue EDOF

        Endpoint: ``GET /api/organisms/{siret}/cpfCatalogUploadStatus``
        """
        return self._client._request(
            method="GET",
            url="/api/organisms/{siret}/cpfCatalogUploadStatus".format(**{"siret": siret}),
            params={},
            **kwargs,
        )
