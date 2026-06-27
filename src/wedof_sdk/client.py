from __future__ import annotations

from collections.abc import Callable, Iterator
from typing import Any

import httpx

from .resources.activities import ActivitiesResource
from .resources.attendees import AttendeesResource
from .resources.certification_folders import CertificationFoldersResource
from .resources.certification_partner_audit_templates import (
    CertificationPartnerAuditTemplatesResource,
)
from .resources.certifications import CertificationsResource
from .resources.evaluations import EvaluationsResource
from .resources.invoices import InvoicesResource
from .resources.jury_session_members import JurySessionMembersResource
from .resources.jury_sessions import JurySessionsResource
from .resources.messages import MessagesResource
from .resources.organisms import OrganismsResource
from .resources.payments import PaymentsResource
from .resources.proposals import ProposalsResource
from .resources.registration_folders import RegistrationFoldersResource
from .resources.registration_folders_reasons import RegistrationFoldersReasonsResource
from .resources.sessions import SessionsResource
from .resources.skills import SkillsResource
from .resources.subscriptions import SubscriptionsResource
from .resources.surveys import SurveysResource
from .resources.training_actions import TrainingActionsResource
from .resources.trainings import TrainingsResource
from .resources.users import UsersResource
from .resources.webhooks import WebhooksResource
from .resources.webhooks_events import WebhooksEventsResource
from .resources.working_contracts import WorkingContractsResource


class WedofClient:
    """Client for the Wedof / CertiPlace API."""

    def __init__(
        self,
        api_key: str,
        *,
        base_url: str = "https://www.wedof.fr",
        timeout: float = 30.0,
        httpx_client: httpx.Client | None = None,
    ) -> None:
        self._api_key = api_key
        self._base_url = base_url.rstrip("/")
        headers = {
            "X-API-KEY": api_key,
            "Accept": "application/json",
            "Content-Type": "application/json",
        }
        self._client = httpx_client or httpx.Client(
            headers=headers, timeout=timeout, base_url=self._base_url
        )
        self.activities = ActivitiesResource(self)
        self.attendees = AttendeesResource(self)
        self.certification_folders = CertificationFoldersResource(self)
        self.certification_partner_audit_templates = CertificationPartnerAuditTemplatesResource(
            self
        )
        self.certifications = CertificationsResource(self)
        self.evaluations = EvaluationsResource(self)
        self.invoices = InvoicesResource(self)
        self.jury_session_members = JurySessionMembersResource(self)
        self.jury_sessions = JurySessionsResource(self)
        self.messages = MessagesResource(self)
        self.organisms = OrganismsResource(self)
        self.payments = PaymentsResource(self)
        self.proposals = ProposalsResource(self)
        self.registration_folders = RegistrationFoldersResource(self)
        self.registration_folders_reasons = RegistrationFoldersReasonsResource(self)
        self.sessions = SessionsResource(self)
        self.skills = SkillsResource(self)
        self.subscriptions = SubscriptionsResource(self)
        self.surveys = SurveysResource(self)
        self.training_actions = TrainingActionsResource(self)
        self.trainings = TrainingsResource(self)
        self.users = UsersResource(self)
        self.webhooks = WebhooksResource(self)
        self.webhooks_events = WebhooksEventsResource(self)
        self.working_contracts = WorkingContractsResource(self)

    def _request(
        self,
        method: str,
        url: str,
        *,
        params: dict[str, Any] | None = None,
        json: Any = None,
        **kwargs: Any,
    ) -> Any:
        response = self._client.request(method, url, params=params, json=json, **kwargs)
        response.raise_for_status()
        if response.status_code == 204 or not response.content:
            return None
        return response.json()

    def paginate(
        self,
        method: Callable[..., Any],
        *,
        limit: int = 100,
        **kwargs: Any,
    ) -> Iterator[Any]:
        """Iterate through all pages of a ``limit``/``page``-paginated endpoint.

        Example::

            for folder in client.paginate(client.registration_folders.get_app_api_registrationfolder_list):
                print(folder["externalId"])
        """
        page = 1
        while True:
            response = method(limit=str(limit), page=str(page), **kwargs)
            items = response
            if isinstance(response, dict):
                items = response.get("items") or response.get("data") or []
            if not isinstance(items, list):
                items = []
            yield from items
            if len(items) < limit:
                break
            page += 1

    def close(self) -> None:
        self._client.close()

    def __enter__(self) -> WedofClient:
        return self

    def __exit__(self, *exc: object) -> None:
        self.close()
