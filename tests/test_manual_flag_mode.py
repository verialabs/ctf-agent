from types import SimpleNamespace

import pytest

from backend.agents.coordinator_core import do_submit_flag as coordinator_record_flag
from backend.tools.core import do_submit_flag as record_flag


class SubmissionMustNeverRun:
    async def submit_flag(self, *_args, **_kwargs):
        raise AssertionError("Automatic flag submission must never be called")


@pytest.mark.asyncio
async def test_solver_flag_tool_only_records_candidate():
    message, confirmed = await record_flag(
        SubmissionMustNeverRun(), "sample-challenge", "flag{candidate}"
    )
    assert "NOT SUBMITTED" in message
    assert "flag{candidate}" in message
    assert confirmed is False


@pytest.mark.asyncio
async def test_coordinator_flag_tool_only_records_candidate():
    deps = SimpleNamespace(results={})
    message = await coordinator_record_flag(deps, "sample-challenge", "flag{candidate}")
    assert "NOT SUBMITTED" in message
    assert deps.results["sample-challenge"]["flag_candidate"] == "flag{candidate}"
    assert deps.results["sample-challenge"]["submit"] == "manual — not submitted"
