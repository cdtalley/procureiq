from __future__ import annotations

import pytest

from agent.graph import resolve_intent


def test_intent_leakage():
    assert resolve_intent("Which suppliers had the biggest price variance?") == "leakage"


def test_intent_maverick():
    assert resolve_intent("Show maverick spend outside contracts") == "maverick"


def test_intent_pvm():
    assert resolve_intent("Explain price volume mix for last month") == "pvm"


def test_agent_blocks_base_tables():
    from agent.graph import _assert_semantic_only
    import pytest

    with pytest.raises(ValueError):
        _assert_semantic_only("select * from fact_spend")
