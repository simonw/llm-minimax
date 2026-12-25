import llm


def test_plugin_is_installed():
    llm.get_model("m2")


def test_m4():
    model = llm.get_model("m4")
    assert model.claude_model_id == "MiniMax-M4"
    assert model.base_url == "https://api.minimax.io/anthropic"


def test_async_m4():
    model = llm.get_async_model("m4")
    assert model.claude_model_id == "MiniMax-M4"
    assert model.base_url == "https://api.minimax.io/anthropic"
