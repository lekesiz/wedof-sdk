from __future__ import annotations

from typing import Any, TYPE_CHECKING

if TYPE_CHECKING:
    from ..client import WedofClient


class JurySessionMembersResource:
    def __init__(self, client: WedofClient) -> None:
        self._client = client

    def get_app_api_jurysessionmember_showforjurysession(
        self, external_id: str, jury_session_external_id: str, **kwargs: Any
    ) -> Any:
        """Récupérer la liste des membres du jury.

        Récupérer la liste des membres du jury par son ExternalId.

        Endpoint: ``GET /api/jurySessionMembers/{jurySessionExternalId}``
        """
        return self._client._request(
            method="GET",
            url="/api/jurySessionMembers/{jurySessionExternalId}".format(
                **{"externalId": external_id, "jurySessionExternalId": jury_session_external_id}
            ),
            params={},
            **kwargs,
        )

    def post_app_api_jurysessionmember_create(self, body: Any = None, **kwargs: Any) -> Any:
        """Créer un membre du jury et l'associer à une session de jury

        Endpoint: ``POST /api/jurySessionMembers``
        """
        return self._client._request(
            method="POST",
            url="/api/jurySessionMembers",
            params={},
            json=body,
            **kwargs,
        )

    def put_app_api_jurysessionmember_update(
        self, jury_session_member_external_id: str, body: Any = None, **kwargs: Any
    ) -> Any:
        """Mettre à jour un membre du jury sur une session de jury

        Endpoint: ``PUT /api/jurySessionMembers/{jurySessionMemberExternalId}``
        """
        return self._client._request(
            method="PUT",
            url="/api/jurySessionMembers/{jurySessionMemberExternalId}".format(
                **{"jurySessionMemberExternalId": jury_session_member_external_id}
            ),
            params={},
            json=body,
            **kwargs,
        )

    def post_app_api_jurysessionmember_addexistingmember(
        self, jury_session_external_id: str, jury_session_member_external_id: str, **kwargs: Any
    ) -> Any:
        """Ajouter un membre du jury existant à une session de jury.

        Ajouter un membre du jury déjà créé à une session de jury.

        Endpoint: ``POST /api/jurySessionMembers/{jurySessionExternalId}/add/{jurySessionMemberExternalId}``
        """
        return self._client._request(
            method="POST",
            url="/api/jurySessionMembers/{jurySessionExternalId}/add/{jurySessionMemberExternalId}".format(
                **{
                    "jurySessionExternalId": jury_session_external_id,
                    "jurySessionMemberExternalId": jury_session_member_external_id,
                }
            ),
            params={},
            **kwargs,
        )

    def delete_app_api_jurysessionmember_delete(
        self,
        jury_session_external_id: str,
        jury_session_member_external_id: str,
        delete_from_all_sessions: str | None = None,
        **kwargs: Any,
    ) -> Any:
        """Supprimer un membre du jury sur une session de jury.

        Endpoint: ``DELETE /api/jurySessionMembers/{jurySessionExternalId}/{jurySessionMemberExternalId}``
        """
        return self._client._request(
            method="DELETE",
            url="/api/jurySessionMembers/{jurySessionExternalId}/{jurySessionMemberExternalId}".format(
                **{
                    "jurySessionExternalId": jury_session_external_id,
                    "jurySessionMemberExternalId": jury_session_member_external_id,
                }
            ),
            params={
                k: v
                for k, v in {"deleteFromAllSessions": delete_from_all_sessions}.items()
                if v is not None
            },
            **kwargs,
        )
