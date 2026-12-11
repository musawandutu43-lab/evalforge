from types import SimpleNamespace
from unittest.mock import patch

import anthropic

from evalforge.providers import ClaudeProvider, OpenAIProvider


def test_openai_provider_generate():
    """Verify OpenAI responses are converted into GenerationResult."""
    mock_response = SimpleNamespace(
        output_text="Hello from OpenAI",
        usage=SimpleNamespace(
            input_tokens=10,
            output_tokens=20,
        ),
    )

    with patch(
        "evalforge.providers.openai_provider.OpenAI"
    ) as mock_openai:
        mock_openai.return_value.responses.create.return_value = mock_response

        provider = OpenAIProvider()
        result = provider.generate("Say hello")

    assert result.text == "Hello from OpenAI"
    assert result.model == "gpt-4.1-mini"
    assert result.input_tokens == 10
    assert result.output_tokens == 20
    assert result.latency_seconds >= 0


def test_claude_provider_generate():
    """Verify Claude responses are converted into GenerationResult."""
    text_block = anthropic.types.TextBlock(
        type="text",
        text="Hello from Claude",
    )

    mock_response = SimpleNamespace(
        content=[text_block],
        usage=SimpleNamespace(
            input_tokens=15,
            output_tokens=25,
        ),
    )

    with patch(
        "evalforge.providers.claude_provider.anthropic.Anthropic"
    ) as mock_anthropic:
        mock_anthropic.return_value.messages.create.return_value = mock_response

        provider = ClaudeProvider()
        result = provider.generate("Say hello")

    assert result.text == "Hello from Claude"
    assert result.model == "claude-sonnet-4-5"
    assert result.input_tokens == 15
    assert result.output_tokens == 25
    assert result.latency_seconds >= 0
