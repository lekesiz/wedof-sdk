from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class EvaluationsResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_evaluation_list(
        self,
        order: Any | None = None,
        for_: Any | None = None,
        siret: str | None = None,
        since: str | None = None,
        training_action_id: str | None = None,
        limit: str | None = None,
        page: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Lister toutes les évaluations pour les actions de formations de l'organisme de l'utilisateur courant. Peut aussi lister les évaluations globales d'un organisme

        Récupère l'ensemble des évaluations liées aux actions de formations de l'organisme de l'utilisateur connecté. Permet aussi d'obtenir les évaluations globales d'un organisme - voir le paramètre 'for'. NOTA : les paramètres sont cumulatifs et deux paramètres incompatibles renverront un résultat vide. Via OAuth2, cet appel nécessite le scope 'evaluation:read'.

        Endpoint: ``GET /api/evaluations``
        """
        return self._client._request(
            method="GET",
            url="/api/evaluations",
            params={
                k: v
                for k, v in {
                    "order": order,
                    "for": for_,
                    "siret": siret,
                    "since": since,
                    "trainingActionId": training_action_id,
                    "limit": limit,
                    "page": page,
                }.items()
                if v is not None
            },
            **kwargs,
        )
