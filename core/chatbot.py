"""Logica principal del chatbot: cascada de proveedores con fallback automatico."""

from core.conversation import Conversation

RESPUESTA_PRECONFIGURADA = (
    "Lo siento, ahora mismo ninguno de los proveedores de IA esta disponible. "
    "Vuelve a intentarlo en unos minutos."
)


class Chatbot:
    """Chatbot con fallback automatico entre proveedores."""

    def __init__(self, providers: list, conversation: Conversation | None = None) -> None:
        self.providers = providers
        self.conversation = conversation or Conversation()

    def ask(self, user_text: str) -> str:
        """Añade la pregunta al historial y devuelve la respuesta completa."""
        self.conversation.add_user(user_text)
        last_error: Exception | None = None

        for provider in self.providers:
            try:
                print(f"\n[{provider.name}]", end=" ", flush=True)
                chunks: list[str] = []
                for chunk in provider.stream_chat(self.conversation.messages):
                    print(chunk, end="", flush=True)
                    chunks.append(chunk)
                response = "".join(chunks).strip()
                if not response:
                    raise RuntimeError(f"{provider.name} no devolvio contenido")
                print()
                self.conversation.add_assistant(response)
                return response
            except Exception as exc:
                last_error = exc
                print(f"\n[aviso] Fallo en {provider.name}: {exc}")
                print("[aviso] Probando con el siguiente proveedor...", flush=True)

        print(f"\n{RESPUESTA_PRECONFIGURADA}")
        if last_error:
            print(f"[detalle] Ultimo error capturado: {last_error}")
        self.conversation.add_assistant(RESPUESTA_PRECONFIGURADA)
        return RESPUESTA_PRECONFIGURADA