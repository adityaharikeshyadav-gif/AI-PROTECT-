# PromptGuard MAS

PromptGuard MAS is a Supervisor-orchestrated Multi-Agent System for Prompt Injection Defense, PII Sanitization, and Token Optimization powered by Gemini 2.5 Flash.

## Overview

Modern LLM applications face two major challenges: prompt security risks (prompt injection, jailbreaks, and sensitive data leaks) and high token costs from verbose user inputs. PromptGuard MAS solves both in a single gated pipeline before a prompt ever reaches your downstream model.

## Multi-Agent Architecture

The system uses a Supervisor-Worker state machine with fail-fast security and a closed-loop quality check:

1. Supervisor Agent: Orchestrates the pipeline, enforces policies, and manages retries.
2. Security Agent: Detects prompt injections, jailbreaks, and instruction overrides. Blocks malicious prompts immediately.
3. PII Sanitizer Agent: Detects and masks sensitive data such as emails, phone numbers, and API keys.
4. Token Optimizer Agent: Compresses the prompt to reduce token count while preserving core intent and constraints.
5. Semantic Verifier Agent: Compares the original and compressed prompts. If meaning is lost, it sends feedback to the Supervisor to trigger a retry.

## Tech Stack

- Backend: Python, FastAPI, Uvicorn, Google GenAI SDK (Gemini 2.5 Flash), Tiktoken, Pydantic
- Frontend: React, TypeScript, Vite, Tailwind CSS

## Project Structure

```text
prompt-guard/
  backend/
    app/
      agents.py
      gemini_client.py
      main.py
      models.py
    .env.example
    requirements.txt
  frontend/
    src/
      App.tsx
      index.css
      main.tsx
    index.html
    package.json
    tailwind.config.js
    tsconfig.json
    vite.config.ts
  .gitignore
  README.md
```

## Setup and Running Locally

### 1. Backend Setup

```bash
cd backend
pip install -r requirements.txt
```

Create a `.env` file in `backend/` based on `.env.example`:

```text
GEMINI_API_KEY=your_gemini_api_key_here
```

Start the FastAPI server:

```bash
uvicorn app.main:app --reload --port 8000
```

### 2. Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173` in your browser. You can also enter your Gemini API key directly in the UI using the Set Gemini Key button.
