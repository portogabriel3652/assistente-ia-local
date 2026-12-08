# Assistente de IA Local por Voz

Um assistente virtual com interface gráfica para Windows que roda inteligência artificial localmente no seu computador, controlado por voz e com integração ao Ollama e à API do Gemini.

## Funcionalidades
- Controle por voz (microfone integrado ou headset)
- Interface gráfica web amigável para Windows
- Execução local com privacidade usando Ollama (`qwen3.5:9b`)
- Integração com a API do Google Gemini e ferramentas de controle/monitoramento do PC

## Pré-requisitos
Antes de rodar o programa, você precisa ter instalado no seu PC:
1. [Python 3](https://www.python.org/downloads/)
2. [Ollama](https://ollama.com/)
3. O modelo baixado via Ollama (`ollama run qwen3.5:9b`)

## Configuração (Chave da API)
Para usar os recursos do Gemini, crie um arquivo chamado `.env` na pasta principal do projeto e adicione a sua chave do Google AI Studio dentro dele:

```env
GEMINI_API_KEY=sua_chave_aqui

```

## Como usar

1. Baixe os arquivos deste repositório.
2. Crie o arquivo `.env` com a sua chave conforme explicado acima.
3. Certifique-se de que o Ollama está aberto rodando em segundo plano.
4. Execute o arquivo principal (`web_app.py`) e comece a conversar.
