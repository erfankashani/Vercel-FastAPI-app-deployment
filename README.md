# Instant — AI-Powered FastAPI App on Vercel

A micro-project demonstrating how to deploy an AI-powered Python web application to production using [Vercel](https://vercel.com). On each visit, it calls the OpenAI API to generate a live, enthusiastic welcome message.

---

## What It Does

| Route | Description |
|-------|-------------|
| `GET /` | Calls OpenAI GPT to generate an enthusiastic welcome announcement and returns it as HTML |
| `GET /env` | Displays the current Vercel environment name and deployment URL |

---

## Technologies Used

| Category | Technology |
|----------|------------|
| Web framework | [FastAPI](https://fastapi.tiangolo.com/) |
| ASGI server | [Uvicorn](https://www.uvicorn.org/) |
| AI / LLM | [OpenAI Python SDK](https://github.com/openai/openai-python) + GPT API |
| Deployment | [Vercel](https://vercel.com) (Python serverless runtime) |
| Language | Python 3 |

---

## Project Structure

```
instant/
├── instant.py        # Root route (/) — calls OpenAI and returns welcome HTML
├── env_instant.py    # /env route — returns Vercel environment info
├── requirements.txt  # Python dependencies
├── vercel.json       # Vercel build + routing config
└── .gitignore
```

---

## Local Development

### 1. Clone & install dependencies

```bash
pip install -r requirements.txt
```

### 2. Set your OpenAI API key

```bash
export OPENAI_API_KEY=sk-...
```

On Windows (PowerShell):
```powershell
$env:OPENAI_API_KEY="sk-..."
```

### 3. Run the app

```bash
uvicorn instant:app --reload
```

The app is now available at `http://localhost:8000`.

> **Note:** The `/env` endpoint reads `VERCEL_ENV` and `VERCEL_URL` which are injected automatically by Vercel. These will be empty when running locally — that is expected.

---

## Deploy to Vercel

### Prerequisites

- [Vercel CLI](https://vercel.com/docs/cli) installed: `npm i -g vercel`
- A Vercel account linked: `vercel login`

### Deploy to a preview URL

```bash
vercel .
```

This creates a temporary preview deployment. Vercel will prompt you to link the project on first run.

### Deploy to production

```bash
vercel --prod
```

This promotes the build to your production domain.

### Set the OpenAI API key in Vercel

Before deploying, add your secret as a Vercel environment variable:

```bash
vercel env add OPENAI_API_KEY
```

Select **Production** (and optionally Preview/Development) when prompted, then paste your key.

Alternatively, set it in the Vercel dashboard under **Project → Settings → Environment Variables**.

---

## Environment Variables

| Variable | Required | Source | Description |
|----------|----------|--------|-------------|
| `OPENAI_API_KEY` | Yes | You | OpenAI API key used to call the GPT model |
| `VERCEL_ENV` | No | Auto (Vercel) | `production`, `preview`, or `development` |
| `VERCEL_URL` | No | Auto (Vercel) | The deployment URL assigned by Vercel |

---

## Vercel Configuration (`vercel.json`)

```json
{
    "builds": [
        { "src": "instant.py",     "use": "@vercel/python" },
        { "src": "env_instant.py", "use": "@vercel/python" }
    ],
    "routes": [
        { "src": "/",    "dest": "instant.py" },
        { "src": "/env", "dest": "env_instant.py" }
    ]
}
```

Each `.py` file is compiled into its own serverless function. The `routes` array maps URL paths to the correct function.
