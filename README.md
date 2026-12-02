# PromptGuard MAS

## 1. Purpose

PromptGuard MAS is a software system that checks user prompts for security risks and reduces the token count of safe prompts.
The system uses five AI agents that work together in a fixed sequence.
The system uses Google Gemini 2.5 Flash as the language model.

## 2. System Architecture

The system has two parts:
- A backend server built with Python and FastAPI.
- A web interface built with React, TypeScript, and Tailwind CSS.

The backend server runs a gated pipeline.
Each agent reads the prompt, does one specific task, and sends the result to the next agent.

## 3. Agents and Functions

### 3.1 Supervisor Agent

The Supervisor Agent controls the pipeline.
It receives the user prompt from the web interface.
It starts each worker agent in the correct order.
It stops the pipeline if the Security Agent finds a threat.
It starts a retry loop if the Semantic Verifier Agent finds a loss of meaning.

### 3.2 Security Agent

The Security Agent checks the user prompt for attacks.
It looks for prompt injection, jailbreak attempts, and system override commands.
It gives the prompt a risk score from 0 to 100.
It sets one of three states:
- SAFE: The prompt has no threats.
- SUSPICIOUS: The prompt has minor risk signs.
- MALICIOUS: The prompt is an attack.

If the state is MALICIOUS, the Supervisor Agent blocks the prompt and stops the pipeline.

### 3.3 PII Sanitizer Agent

The PII Sanitizer Agent protects private data.
It scans the prompt for email addresses, phone numbers, API keys, and passwords.
It replaces each private item with a safe label, such as `[EMAIL]` or `[API_KEY]`.
It does not change the other words in the prompt.

### 3.4 Token Optimizer Agent

The Token Optimizer Agent reduces the length of the prompt.
It removes unnecessary words and repeated text.
It keeps all instructions, constraints, and safe labels.
The goal is to lower the token count and reduce model cost.

### 3.5 Semantic Verifier Agent

The Semantic Verifier Agent checks the quality of the compressed prompt.
It compares the original prompt with the compressed prompt.
It calculates a fidelity score from 0 to 100.
If the fidelity score is 80 or higher, the prompt passes.
If the fidelity score is below 80, the Semantic Verifier Agent sends feedback to the Supervisor Agent.
The Supervisor Agent then tells the Token Optimizer Agent to try again.

## 4. Project Files

```text
prompt-guard/
  backend/
    app/
      agents.py         Defines the five agents and the pipeline logic.
      gemini_client.py  Connects to the Gemini API and counts tokens.
      main.py           Starts the FastAPI server and API endpoints.
      models.py         Defines the data structures for requests and responses.
    .env.example        Shows the required environment variable.
    requirements.txt    Lists the required Python packages.
  frontend/
    src/
      App.tsx           Renders the web interface and agent trace.
      index.css         Loads Tailwind CSS styles.
      main.tsx          Starts the React application.
    index.html          Defines the HTML page.
    package.json        Lists the required Node packages.
    vite.config.ts      Configures the development server and API proxy.
  .gitignore            Excludes secret files and build folders from Git.
  README.md             Explains the project.
```

## 5. Installation and Startup

### 5.1 Start the Backend Server

1. Open a terminal in the `backend` folder.
2. Install the Python packages:
   ```bash
   pip install -r requirements.txt
   ```
3. Create a `.env` file in the `backend` folder and add your API key:
   ```text
   GEMINI_API_KEY=your_gemini_api_key_here
   ```
4. Start the backend server:
   ```bash
   uvicorn app.main:app --reload --port 8000
   ```

### 5.2 Start the Frontend Server

1. Open a second terminal in the `frontend` folder.
2. Install the Node packages:
   ```bash
   npm install
   ```
3. Start the frontend server:
   ```bash
   npm run dev
   ```
4. Open `http://localhost:5173` in a web browser.

## 6. Operation

1. Enter a prompt in the text box, or select a sample preset.
2. Set the target compression ratio and the maximum retry count.
3. Click Analyze and Optimize.
4. View the security verdict, token savings, fidelity score, and agent execution trace.
5. Copy the clean prompt for use in your downstream application.
