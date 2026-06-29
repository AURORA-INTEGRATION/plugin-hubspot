"""HubSpot connector — Create contact."""
from __future__ import annotations

from aurora_engine.connector_helper import get_connector_config

from connectors.hubspot.client import request


def run(input: dict, context: dict) -> dict:
    config = get_connector_config("hubspot", input["hubspot_alias"])
    return request(config, "POST", "crm/v3/objects/contacts",
                   json_body={"properties": input["properties"]})
