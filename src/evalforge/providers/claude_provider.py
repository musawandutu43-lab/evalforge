"""Anthropic Claude provider implementation."""

import os
import time

import anthropic

from evalforge.providers.base import BaseProvider, GenerationResult


class ClaudeProvider(BaseProvider):
    """Generate responses using Anthropic Claude models."""

    def __init__(self, model: str = "claude-sonnet-4-5"):
        self.model = model
        self.client = anthropic.Anthropic(
            api_key=os.getenv("ANTHROPIC_API_KEY")
        )

    def generate(self, prompt: str) -> GenerationResult:
        start_time = time.perf_counter()

        response = self.client.messages.create(
            model=self.model,
            max_tokens=1024,
            messages=[
                {"role": "user", "content": prompt}
            ],
        )

        latency = time.perf_counter() - start_time

        text = "".join(
            block.text
            for block in response.content
            if isinstance(block, anthropic.types.TextBlock)
        )

        return GenerationResult(
            text=text,
            model=self.model,
            input_tokens=response.usage.input_tokens,
            output_tokens=response.usage.output_tokens,
            latency_seconds=latency,
        )
