"""OpenAI provider implementation."""

import os
import time

from openai import OpenAI

from evalforge.providers.base import BaseProvider, GenerationResult


class OpenAIProvider(BaseProvider):
    """Generate responses using OpenAI models."""

    def __init__(self, model: str = "gpt-4.1-mini"):
        self.model = model
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def generate(self, prompt: str) -> GenerationResult:
        start_time = time.perf_counter()

        response = self.client.responses.create(
            model=self.model,
            input=prompt,
        )

        latency = time.perf_counter() - start_time

        usage = response.usage

        return GenerationResult(
            text=response.output_text,
            model=self.model,
            input_tokens=usage.input_tokens if usage else 0,
            output_tokens=usage.output_tokens if usage else 0,
            latency_seconds=latency,
        )
