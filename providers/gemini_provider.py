"""Proveedor Google Gemini usando el SDK google-genai en modo streaming."""

from collections.abc import Iterator

from google import genai
from google.genai import types


class GeminiProvider:
    """Genera respuestas con la API de Google Gemini (streaming)."""

    name = "Google Gemini"

    def __init__(self, model: str = "gemini-2.5-flash") -> None:
        self.model = model
        self._client: genai.Client | None = None

    @property
    def client(self) -> genai.Client:
        if self._client is None:
            self._client = genai.Client()
        return self._client

    def stream_chat(self, messages: list[dict]) -> Iterator[str]:
        system_parts = [m["content"] for m in messages if m["role"] == "developer"]
        contents = []
        for message in messages:
            role = message["role"]
            if role == "developer":
                continue
            mapped_role = "model" if role == "assistant" else "user"
            contents.append(types.Content(role=mapped_role, parts=[types.Part(text=message["content"])]))

        config = types.GenerateContentConfig(
            system_instruction="\n\n".join(system_parts) if system_parts else None,
        )
        for chunk in self.client.models.generate_content_stream(
            model=self.model,
            contents=contents,
            config=config,
        ):
            text = getattr(chunk, "text", None)
            if text:
                yield text