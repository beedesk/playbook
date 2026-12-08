from helpers import FIXTURES, assert_flagged, flagged

RULE = "PY-LLM-GATEWAY-ONLY"
CLIENT = FIXTURES / "llm" / "client.py"
GATEWAY = FIXTURES / "llm" / "gateway.py"


def _enabled(allowed):
    return {"rules": {RULE: {"enabled": True, "allowed": allowed, "sdks": ["openai", "anthropic"]}}}


def test_llm_off_by_default():
    assert flagged(CLIENT, RULE) == []


def test_llm_default_sdks_include_the_common_clients():
    assert flagged(CLIENT, RULE, {"rules": {RULE: {"enabled": True, "allowed": []}}})


def test_llm_flags_import_and_client_outside_gateway():
    assert_flagged(
        CLIENT,
        RULE,
        ["import openai", "from anthropic import Anthropic", "openai.OpenAI()", "Anthropic()"],
        _enabled([]),
    )
    messages = {item.message for item in flagged(CLIENT, RULE, _enabled([]))}
    assert any("Import openai" in message for message in messages)
    assert any("gateway module" in message for message in messages)


def test_llm_allows_configured_gateway():
    assert flagged(GATEWAY, RULE, _enabled(["gateway.py"])) == []
    assert flagged(CLIENT, RULE, _enabled(["gateway.py"]))
