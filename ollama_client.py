import json
import requests

OLLAMA_URL = "http://localhost:11434"
DEFAULT_MODEL = "qwen3.5:9b"


def check_ollama_status(model: str = DEFAULT_MODEL) -> tuple[bool, str]:
    """Verifica se o serviço do Ollama está ativo e se o modelo está disponível."""
    try:
        resp = requests.get(f"{OLLAMA_URL}/api/tags", timeout=3)
        resp.raise_for_status()
        dados = resp.json()
        modelos = [m.get("name", "") for m in dados.get("models", [])]

        if any(model in nome for nome in modelos):
            return True, f"Online ({model})"
        return False, f"Ollama online, mas '{model}' não encontrado"
    except Exception:
        return False, "Ollama offline (verifique o app)"


def ask_assistant(prompt_usuario: str, stats: dict, model: str = DEFAULT_MODEL) -> str:
    """Envia a pergunta do usuário junto com os dados atuais do PC para o Ollama."""
    system_prompt = (
        "Você é um assistente local de otimização de PC no Windows, integrado a uma interface gráfica. "
        "Responda sempre em português, de forma direta, prática e segura. "
        "Nunca invente comandos destrutivos nem peça para o usuário sair digitando comandos arriscados. "
        "Use os dados reais de telemetria fornecidos para orientar sobre memória RAM, processos e desempenho."
    )

    mensagem_completa = (
        f"Telemetria atual do PC:\n{stats}\n\n"
        f"Pedido do usuário: {prompt_usuario}"
    )

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": mensagem_completa},
        ],
        "stream": False,
    }

    try:
        resp = requests.post(f"{OLLAMA_URL}/api/chat", json=payload, timeout=300)
        resp.raise_for_status()
        data = resp.json()
        return data.get("message", {}).get("content", "Sem resposta do modelo.")
    except Exception as e:
        return f"Erro ao falar com o Ollama: {e}"


def stream_assistant(prompt_usuario: str, stats: dict, model: str = DEFAULT_MODEL):
    """Gera trechos de resposta do Ollama em tempo real (streaming)."""
    system_prompt = (
        "Você é um assistente local de otimização de PC no Windows, integrado a uma interface gráfica. "
        "Responda sempre em português, de forma direta, prática e segura. "
        "Nunca invente comandos destrutivos nem peça para o usuário sair digitando comandos arriscados. "
        "Use os dados reais de telemetria fornecidos para orientar sobre memória RAM, processos e desempenho."
    )

    mensagem_completa = (
        f"Telemetria atual do PC:\n{stats}\n\n"
        f"Pedido do usuário: {prompt_usuario}"
    )

    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": mensagem_completa},
        ],
        "stream": True,
    }

    try:
        with requests.post(f"{OLLAMA_URL}/api/chat", json=payload, stream=True, timeout=300) as resp:
            resp.raise_for_status()
            for linha in resp.iter_lines(decode_unicode=True):
                if not linha:
                    continue
                dado = json.loads(linha)
                trecho = dado.get("message", {}).get("content", "")
                if trecho:
                    yield trecho
                if dado.get("done"):
                    break
    except Exception as e:
        yield f"\nErro ao falar com o Ollama: {e}"