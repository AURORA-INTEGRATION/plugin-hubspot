"""Shared client for the `hubspot` connector (CRM v3 API)."""
from __future__ import annotations

from typing import Any

import httpx

_BASE = "https://api.hubapi.com"


def request(config: dict[str, Any], method: str, path: str,
            json_body: dict | None = None, params: dict | None = None) -> dict[str, Any]:
    url = f"{_BASE}/{path.lstrip('/')}"
    headers = {"Authorization": f"Bearer {config.get('access_token', '')}"}
    with httpx.Client(timeout=30) as client:
        resp = client.request(method.upper(), url, headers=headers, json=json_body, params=params)
    try:
        body = resp.json() if resp.content else None
    except ValueError:
        body = resp.text
    return {"status_code": resp.status_code, "body": body}


def test_connection(config: dict[str, Any]) -> dict[str, Any]:
    r = request(config, "GET", "crm/v3/objects/contacts", params={"limit": 1})
    return {"ok": r["status_code"] < 400, "status_code": r["status_code"]}
