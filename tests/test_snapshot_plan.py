from __future__ import annotations

import json
from pathlib import Path

from implementation.reference_server import handle

ROOT = Path(__file__).resolve().parents[1]


def _phase(phase: str, payload: dict) -> dict:
    return handle(
        {
            "id": phase,
            "jsonrpc": "2.0",
            "method": "phase",
            "params": {
                "integration": {"identity": "repo.gitlab.plan", "version": "0.1.0"},
                "payload": payload,
                "phase": phase,
                "protocol": "mint.protocol/v0",
                "schema": "mint.protocol.request/v0",
            },
        }
    )


def test_observe_and_plan_read_gitlab_ci_snapshot() -> None:
    observe_payload = json.loads((ROOT / "fixtures" / "observe.json").read_text(encoding="utf-8"))
    plan_payload = json.loads((ROOT / "fixtures" / "plan.json").read_text(encoding="utf-8"))
    observed = _phase("observe", observe_payload)
    assert "error" not in observed
    snapshot = observed["result"]["payload"]["snapshot"]
    assert snapshot["projectId"] == "opsdevcode/demo"
    assert snapshot["stages"] == ["lint", "test"]
    assert observed["result"]["payload"]["condition"] == "aligned"
    planned = _phase("plan", plan_payload)
    assert "error" not in planned
    actions = [item["action"] for item in planned["result"]["payload"]["operations"]]
    assert actions == ["ci.job.ensure", "ci.job.ensure"]
    assert planned["result"]["payload"]["operations"][0]["desired"]["stage"] == "lint"


def test_describe_executable_is_gitlab() -> None:
    described = _phase("describe", {})
    assert described["result"]["payload"]["implementation"]["executable"] == (
        "mint-integration-gitlab"
    )