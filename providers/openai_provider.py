"""Proveedor OpenAI usando la API Responses en modo streaming."""

from collections.abc import Iterator

from openai import OpenAI


class OpenAIProvider:
    """Genera respuestas con la API Responses de OpenAI (streaming)."""

    name = "OpenAI"

    def __init__(self, model: str = "gpt-4.1-mini") -> None:
        self.model = model
        self._client: OpenAI | None = None

    @property
    def client(self) -> OpenAI:
        if self._client is None:
            self._client = OpenAI()
        return self._client

    def stream_chat(self, messages: list[dict]) -> Iterator[str]:
        stream = self.client.responses.create(
            model=self.model,
            input=messages,
            stream=True,
        )
        for event in stream:
            if getattr(event, "type", None) == "response.output_text.delta":
                delta = getattr(event, "delta", None)
                if delta:
                    yield delta