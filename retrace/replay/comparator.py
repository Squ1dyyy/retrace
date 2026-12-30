"""Response comparator for replay verification (HTTP status + top-level JSON keys)."""

from __future__ import annotations

import json
from typing import Any

from retrace.models import ExchangeRecord, ReplayComparison


def _parse_json(text: str | None) -> tuple[bool, Any]:
    if not text or not text.strip():
        return False, None
    try:
        return True, json.loads(text)
    except json.JSONDecodeError:
        return False, None


def compare_responses(
    exchange: ExchangeRecord,
    *,
    url: str,
    replay_status: int,
    replay_body_text: str | None,
    pydantic_validated: bool | None = None,
) -> ReplayComparison:
    """Compare replayed HTTP status and top-level JSON keys against the original exchange."""
    orig_status = exchange.status_code
    status_match = replay_status == orig_status
    auth_blocked = (200 <= orig_status < 300) and (replay_status in (401, 403))

    orig_is_json, orig_data = _parse_json(exchange.response_body_text)
    json_checked = False
    missing_keys: list[str] = []
    extra_keys: list[str] = []
    keys_match = True
    error: str | None = None

    if orig_is_json and status_match:
        json_checked = True
        rep_is_json, rep_data = _parse_json(replay_body_text)
        if not rep_is_json:
            keys_match = False
            error = "Replay response body is not valid JSON."
            if isinstance(orig_data, dict):
                missing_keys = sorted(str(k) for k in orig_data)
        elif isinstance(orig_data, dict):
            if isinstance(rep_data, dict):
                orig_keys = {str(k) for k in orig_data}
                rep_keys = {str(k) for k in rep_data}
                missing_keys = sorted(orig_keys - rep_keys)
                extra_keys = sorted(rep_keys - orig_keys)
                keys_match = not missing_keys and not extra_keys
            else:
                keys_match = False
                missing_keys = sorted(str(k) for k in orig_data)
                error = "Expected JSON object in replay response."
        elif isinstance(orig_data, list):
            if not isinstance(rep_data, list):
                keys_match = False
                error = "Expected JSON array in replay response."
            elif (
                orig_data
                and rep_data
                and isinstance(orig_data[0], dict)
                and isinstance(rep_data[0], dict)
            ):
                orig_keys = {str(k) for k in orig_data[0]}
                rep_keys = {str(k) for k in rep_data[0]}
                missing_keys = sorted(orig_keys - rep_keys)
                extra_keys = sorted(rep_keys - orig_keys)
                keys_match = not missing_keys and not extra_keys

    return ReplayComparison(
        exchange_id=exchange.id,
        method=exchange.method,
        url=url,
        original_status=orig_status,
        replay_status=replay_status,
        status_match=status_match,
        auth_blocked=auth_blocked,
        json_checked=json_checked,
        missing_keys=missing_keys,
        extra_keys=extra_keys,
        keys_match=keys_match,
        pydantic_validated=pydantic_validated,
        error=error,
    )
