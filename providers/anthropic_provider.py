"""Proveedor Anthropic (Claude) usando el SDK oficial en modo streaming."""

from collections.abc import Iterator

from anthropic import Anthropic


class AnthropicProvider:
    """Genera respuestas con la API Messages de Anthropic (streaming)."""

    name = "Anthropic Claude"

    def __init__(self, model: str = "claude-3-5-haiku-latest", max_tokens: int = 1024) -> None:
        self.model = model
        self.max_tokens = max_tokens
        self._client: Anthropic | None = None

    @property
    def client(self) -> Anthropic:
        if self._client is None:
            self._client = Anthropic()
        return self._client

    def stream_chat(self, messages: list[dict]) -> Iterator[str]:
        system_parts = [m["content"] for m in messages if m["role"] == "developer"]
        anthropic_messages = [
            {"role": "assistant" if m["role"] == "assistant" else "user", "content": m["content"]}
            for m in messages
            if m["role"] in {"user", "assistant"}
        ]
        with self.client.messages.stream(
            model=self.model,
            max_tokens=self.max_tokens,
            system="\n\n".join(system_parts) if system_parts else None,
            messages=anthropic_messages,
        ) as stream:
            for text in stream.text_stream:
                if text:
                    yield text