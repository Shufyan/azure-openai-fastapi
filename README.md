# Azure OpenAI FastAPI Boilerplate

This repo is a minimal FastAPI boilerplate for calling Azure OpenAI's Chat Completions API. It is intended as a starting point for small services, experiments, or as a building block inside a larger app.

## Features
- FastAPI app with a single AI router
- Simple service layer wrapping the Azure OpenAI client
- Pydantic request model for prompt input
- Centralized config via environment variables
- Ready for local development using `.env.local`

## Project Structure

- `app/main.py` – FastAPI application instance and router wiring
- `app/config.py` – Settings loaded from environment variables using `python-dotenv`
- `app/routers/ai_router.py` – `/ai/generate` endpoint for text generation
- `app/services/openai_service.py` – `OpenAIService` that talks to Azure OpenAI
- `requirements.txt` – Python dependencies
- `.env` – **ignored by git** (local-only secrets)
- `.env.local` – optional example / shared env file that **can be committed**

## Environment Configuration

The app loads environment variables via `load_dotenv()` in `app/config.py`. By default, `python-dotenv` loads from a `.env` file in the project root.

Required variables:

- `AZURE_OPENAI_API_KEY` – your Azure OpenAI API key
- `AZURE_OPENAI_ENDPOINT` – e.g. `https://<your-resource-name>.openai.azure.com`
- `AZURE_OPENAI_DEPLOYMENT` – deployment name of your model (e.g. `gpt-4o-mini`)
- `AZURE_OPENAI_API_VERSION` – e.g. `2024-02-15-preview`

Optional tuning parameters (with defaults):

- `AZURE_OPENAI_MAX_TOKENS` (default: `2048`)
- `AZURE_OPENAI_TEMPERATURE` (default: `0.7`)
- `AZURE_OPENAI_TOP_P` (default: `1.0`)
- `AZURE_OPENAI_FREQUENCY_PENALTY` (default: `0.0`)
- `AZURE_OPENAI_PRESENCE_PENALTY` (default: `0.0`)

### Recommended .env / .env.local Usage

This repo is configured so that:

- `.env` **is ignored by git** (see `.gitignore`). Use this for real secrets on your machine.
- `.env.local` **is tracked by git**. Use this as a template or for non-sensitive defaults.

Typical workflow:

1. Create `.env.local` with sample or non-sensitive values:
   ```env
   AZURE_OPENAI_ENDPOINT=https://your-resource-name.openai.azure.com
   AZURE_OPENAI_DEPLOYMENT=gpt-4o-mini
   AZURE_OPENAI_API_VERSION=2024-02-15-preview
   # Leave the real key out, or use a placeholder
   AZURE_OPENAI_API_KEY=YOUR_KEY_HERE
   ```
2. Copy it to `.env` locally and fill in your real secrets:
   ```bash
   cp .env.local .env
   ```
3. Edit `.env` (which is not committed) to put your real `AZURE_OPENAI_API_KEY` and other private values.

Because `.env` is loaded by `python-dotenv`, both the FastAPI app and any scripts using `app.config.settings` will see the same configuration.

## Installation

1. Create and activate a virtual environment (optional but recommended):
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # macOS/Linux
   # .venv\\Scripts\\activate  # Windows
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Configure your `.env` as described above.

## Running the App Locally

From the project root:

```bash
uvicorn app.main:app --reload
```

The API will be available at:

- OpenAPI docs: http://127.0.0.1:8000/docs
- Root app: http://127.0.0.1:8000

## Using the AI Endpoint

The main AI endpoint is:

- `POST /ai/generate`

Request body:

```json
{
  "prompt": "Tell me a joke about FastAPI"
}
```

Example `curl` request:

```bash
curl -X POST \
  http://127.0.0.1:8000/ai/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Hello from FastAPI + Azure OpenAI!"}'
```

Response shape:

```json
{
  "response": "...model generated text..."
}
```

## Reusing as a Boilerplate

To reuse this repo as a boilerplate:

1. Clone or copy it into a new project folder.
2. Adjust `app/services/openai_service.py` if you need different system prompts or additional parameters.
3. Add new routers under `app/routers/` and include them in `app/main.py`.
4. Extend `app/config.py` with any extra environment variables you need.
5. Update `.env.local` to reflect your team's default configuration while keeping real secrets only in `.env`.

This structure keeps your Azure OpenAI integration isolated in a small, testable service layer while the FastAPI routing can grow independently.
