"""Shared interface for LLM providers."""

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class GenerationResult:
    """Standardized response returned by an LLM provider."""

    text: str
    model: str
    input_tokens: int = 0
    output_tokens: int = 0
    latency_seconds: float = 0.0


class BaseProvider(ABC):
    """Abstract interface implemented by all LLM providers."""

    @abstractmethod
    def generate(self, prompt: str) -> GenerationResult:
        """Generate a response from the configured language model."""
        raise NotImplementedError
