# Text2SQL with LangChain + LangGraph (Ollama version)

## Setup
1. Install [Ollama](https://ollama.ai/download)
2. Pull a model:
   ```bash
   ollama pull mistral
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Copy `.env.example` to `.env` and configure your provider (`ollama` or `openai`).
5. Run:
   ```bash
   python -m src.app "Top 3 highest paid employees in Engineering"
   ```
