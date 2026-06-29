"""HubSpot connector — Search contacts."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.hubspot.client import request


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("hubspot", input["hubspot_alias"])
    body = {
        "filterGroups": [{"filters": [{
            "propertyName": input["property"],
            "operator": input.get("operator", "EQ"),
            "value": input["value"],
        }]}],
        "limit": input.get("limit", 10),
    }
    return request(config, "POST", "crm/v3/objects/contacts/search", json_body=body)
