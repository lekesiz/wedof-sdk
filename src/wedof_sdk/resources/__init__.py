from __future__ import annotations

from .activities import ActivitiesResource
from .attendees import AttendeesResource
from .certification_folders import CertificationFoldersResource
from .certification_partner_audit_templates import CertificationPartnerAuditTemplatesResource
from .certifications import CertificationsResource
from .evaluations import EvaluationsResource
from .invoices import InvoicesResource
from .jury_session_members import JurySessionMembersResource
from .jury_sessions import JurySessionsResource
from .messages import MessagesResource
from .organisms import OrganismsResource
from .payments import PaymentsResource
from .proposals import ProposalsResource
from .registration_folders import RegistrationFoldersResource
from .registration_folders_reasons import RegistrationFoldersReasonsResource
from .sessions import SessionsResource
from .skills import SkillsResource
from .subscriptions import SubscriptionsResource
from .surveys import SurveysResource
from .training_actions import TrainingActionsResource
from .trainings import TrainingsResource
from .users import UsersResource
from .webhooks import WebhooksResource
from .webhooks_events import WebhooksEventsResource
from .working_contracts import WorkingContractsResource

__all__ = [
    "ActivitiesResource",
    "AttendeesResource",
    "CertificationFoldersResource",
    "CertificationPartnerAuditTemplatesResource",
    "CertificationsResource",
    "EvaluationsResource",
    "InvoicesResource",
    "JurySessionMembersResource",
    "JurySessionsResource",
    "MessagesResource",
    "OrganismsResource",
    "PaymentsResource",
    "ProposalsResource",
    "RegistrationFoldersReasonsResource",
    "RegistrationFoldersResource",
    "SessionsResource",
    "SkillsResource",
    "SubscriptionsResource",
    "SurveysResource",
    "TrainingActionsResource",
    "TrainingsResource",
    "UsersResource",
    "WebhooksEventsResource",
    "WebhooksResource",
    "WorkingContractsResource",
]
