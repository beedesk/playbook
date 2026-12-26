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


def test_llm_allowlist_rejects_suffix_lookalike(tmp_path):
    source = "import openai\n"
    allowed = tmp_path / "app" / "gateway.py"
    lookalike = tmp_path / "notapp" / "gateway.py"
    for path in (allowed, lookalike):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(source, encoding="utf-8")
    file_rule = _enabled(["app/gateway.py"])
    assert flagged(allowed, RULE, file_rule) == []
    assert flagged(lookalike, RULE, file_rule)


def test_llm_allowlist_matches_multipart_directory(tmp_path):
    nested = tmp_path / "app" / "gateway" / "client.py"
    nested.parent.mkdir(parents=True, exist_ok=True)
    nested.write_text("import openai\n", encoding="utf-8")
    assert flagged(nested, RULE, _enabled(["app/gateway/"])) == []


def test_llm_flags_google_genai_child_import(tmp_path):
    path = tmp_path / "consumer.py"
    path.write_text("from google import genai\n\nclient = genai.Client()\n", encoding="utf-8")
    config = {"rules": {RULE: {"enabled": True, "allowed": []}}}
    lines = {item.line for item in flagged(path, RULE, config)}
    assert 1 in lines
    assert 3 in lines


def test_llm_flags_aliased_google_genai_import(tmp_path):
    path = tmp_path / "consumer.py"
    path.write_text("from google import genai as g\n\nclient = g.Client()\n", encoding="utf-8")
    config = {"rules": {RULE: {"enabled": True, "allowed": []}}}
    lines = {item.line for item in flagged(path, RULE, config)}
    assert 1 in lines
    assert 3 in lines


def test_llm_allows_unrelated_google_import(tmp_path):
    path = tmp_path / "consumer.py"
    path.write_text("from google import protobuf\n\nvalue = protobuf\n", encoding="utf-8")
    config = {"rules": {RULE: {"enabled": True, "allowed": []}}}
    assert flagged(path, RULE, config) == []
