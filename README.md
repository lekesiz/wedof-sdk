# Wedof SDK

A Python SDK for the [Wedof / CertiPlace API](https://www.wedof.fr/api/doc/).

## Features

- Covers all **189 operations** across **140 API paths** documented in the Wedof OpenAPI spec.
- `X-API-KEY` authentication.
- `limit`/`page` pagination helper.
- Auto-generated Pydantic v2 models from the official OpenAPI spec.
- Resource-oriented API grouped by domain: `registration_folders`, `certification_folders`, `attendees`, etc.

## Installation

```bash
pip install -e .
```

## Quick Start

```python
from wedof_sdk import WedofClient

client = WedofClient(api_key="YOUR_API_KEY")

# List registration folders
for folder in client.paginate(client.registration_folders.get_registration_folders):
    print(folder["id"], folder.get("externalId"))

# Create an activity
client.activities.post_app_api_activity_create(
    entity_class="RegistrationFolder",
    entity_id="FOLDER-123",
    body={"title": "Follow-up", "type": "phone"},
)

client.close()
```

## Pagination

List endpoints return paginated results using `limit` and `page` query parameters. Use `client.paginate(...)` to iterate through all pages automatically:

```python
for folder in client.paginate(client.registration_folders.get_registration_folders, limit="50"):
    print(folder["id"])
```

## Resource Groups

| Resource | Example methods |
|----------|-----------------|
| `client.activities` | `get_app_api_activity_list`, `post_app_api_activity_create` |
| `client.attendees` | `get_show_attendee_by_id`, `put_app_api_attendee_update` |
| `client.certification_folders` | `get_app_api_certificationfolder_list`, `post_app_api_certificationfolder_create` |
| `client.registration_folders` | `get_app_api_registrationfolder_list`, `post_app_api_registrationfolder_create` |
| `client.proposals` | `get_app_api_proposal_list`, `post_app_api_proposal_create` |
| `client.working_contracts` | `get_app_api_workingcontract_list`, `post_app_api_workingcontract_create` |
| `client.messages` | `post_app_application_messagetemplates_message_create` |

See `src/wedof_sdk/resources/` for the full list of generated methods.

## Development

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## Docs

- `docs/wedof-openapi.json` — official Wedof OpenAPI spec
- `docs/wedof-endpoints.json` — generated endpoint catalog
