from __future__ import annotations

import pytest

from app.llm import ChatCompletionsClient, LLMError


def test_connection_reset_is_reported_as_provider_error(monkeypatch):
    def reset_connection(*args, **kwargs):
        raise ConnectionResetError("connection reset")

    monkeypatch.setattr("app.llm.urllib.request.urlopen", reset_connection)
    client = ChatCompletionsClient("http://localhost/v1", "test-token", "test-model")
    with pytest.raises(LLMError, match="endpoint недоступен"):
        client.complete([{"role": "user", "content": "test"}])
