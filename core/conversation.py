"""Gestion del historial de conversacion en memoria."""


class Conversation:
    """Mantiene el historial completo de mensajes usuario-asistente."""

    def __init__(self, system_prompt: str | None = None) -> None:
        self._messages: list[dict] = []
        if system_prompt:
            self._messages.append({"role": "developer", "content": system_prompt})

    @property
    def messages(self) -> list[dict]:
        """Devuelve el historial completo."""
        return list(self._messages)

    def add_user(self, content: str) -> None:
        self._messages.append({"role": "user", "content": content})

    def add_assistant(self, content: str) -> None:
        self._messages.append({"role": "assistant", "content": content})