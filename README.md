# Hands On Self Help

Hands On Self Help is a simple Streamlit application that connects to a local Ollama model.
It lets users describe a moment of discomfort and receive a short reflective response.

The project is designed as a practical exercise to learn:
- how to build a lightweight Python UI with Streamlit,
- how to call a local LLM through Ollama,
- and how to package the setup with reproducible dependencies.

## How It Works

1. The app starts a Streamlit web interface.
2. The user enters text in a prompt area.
3. The app sends the prompt to an Ollama model.
4. The generated response is displayed in the UI.

## Prerequisites

Before running the app, make sure you have:
- Python 3.10+ installed,
- Ollama installed and running locally,
- the selected model available in Ollama (example: `llama3.2:3b`).

Useful Ollama commands:

```bash
# Start Ollama service (if not already running)
ollama serve

# Pull model used by the app
ollama pull llama3.2:3b
```

## Setup

1. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

If `requirements.txt` does not exist yet, install manually:

```bash
pip install streamlit ollama
```

3. (Optional) Freeze dependencies:

```bash
python -m pip freeze > requirements.txt
```

## Run The Application

From the project root:

```bash
source .venv/bin/activate
streamlit run main.py
```

Then open the URL shown in your terminal (usually `http://localhost:8501`).

## Troubleshooting

- If the page loads but no response is generated:
	- verify Ollama is running,
	- verify the model exists locally,
	- confirm the host in `main.py` matches your Ollama endpoint.
- If `streamlit` command is not found:
	- activate `.venv` first,
	- reinstall dependencies with `pip install -r requirements.txt`.
- If the app exits unexpectedly:
	- run again from terminal and check the Python traceback for details.

## Project Structure

```text
.
|- main.py          # Streamlit app entrypoint
|- requirements.txt # Python dependencies
|- README.md        # Project documentation
```