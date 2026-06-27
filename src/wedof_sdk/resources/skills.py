from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class SkillsResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_skill_show(self, id: int, **kwargs: Any) -> Any:
        """Récupérer une compétence

        Renvoie le détail d'une compétence (bloc de compétences, compétence ou critère) à partir de son identifiant technique.

        Endpoint: ``GET /api/skills/{id}``
        """
        return self._client._request(
            method="GET",
            url="/api/skills/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def put_app_api_skill_update_1(self, id: int, body: Any = None, **kwargs: Any) -> Any:
        """Mettre à jour une compétence

        Met à jour une compétence. Un bloc de compétences d'une certification RNCP n'est pas modifiable (hormis son badge).

        Endpoint: ``PUT /api/skills/{id}``
        """
        return self._client._request(
            method="PUT",
            url="/api/skills/{id}".format(**{"id": id}),
            params={},
            json=body,
            **kwargs,
        )

    def delete_app_api_skill_delete(self, id: int, **kwargs: Any) -> Any:
        """Supprimer une compétence

        Supprime une compétence. La suppression est impossible si la compétence possède des sous-compétences, si des grilles d'évaluation y sont rattachées, ou s'il s'agit d'un bloc de compétences d'une certification RNCP.

        Endpoint: ``DELETE /api/skills/{id}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/skills/{id}".format(**{"id": id}),
            params={},
            **kwargs,
        )

    def get_app_api_skill_list(
        self,
        order: Any | None = None,
        certif_info: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        sort: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister les compétences d'une certification

        Renvoie la liste des compétences (blocs de compétences, compétences et critères) d'une certification. Pour une certification RS le tableau contient les compétences ; pour une certification RNCP / interne il contient les blocs de compétences, chacun exposant ses compétences via `individualSkills`.

        Endpoint: ``GET /api/skills``
        """
        return self._client._request(
            method="GET",
            url="/api/skills",
            params={
                k: v
                for k, v in {
                    "order": order,
                    "certifInfo": certif_info,
                    "limit": limit,
                    "page": page,
                    "sort": sort,
                }.items()
                if v is not None
            },
            **kwargs,
        )

    def post_app_api_skill_create(self, body: Any = None, **kwargs: Any) -> Any:
        """Créer une compétence

        Ajoute une compétence à une certification dont l'organisme courant est certificateur. Le `type` autorisé et l'obligation d'un `parentSkillId` dépendent du type de certification (RS, RNCP, interne) et du type de la compétence parente.

        Endpoint: ``POST /api/skills``
        """
        return self._client._request(
            method="POST",
            url="/api/skills",
            params={},
            json=body,
            **kwargs,
        )
