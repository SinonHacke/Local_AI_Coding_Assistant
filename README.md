# Local AI Coding Assistant

## MLOps Lab 6 Assignment

### Project Overview

A Local AI Coding Assistant developed using Qwen2.5-Coder 3B, Ollama, FastAPI and Gradio. The application provides programming assistance through a custom graphical user interface and runs locally without requiring a cloud API key.

## Features

- Code generation
- Code explanation
- Code debugging
- Code optimization
- Multiple programming languages
- Adjustable model temperature
- Execution time measurement
- Generated token count
- Error handling
- Local LLM inference

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.10.9 | Programming language |
| Qwen2.5-Coder 3B | Large language model |
| Ollama | Local model serving |
| Gradio | Graphical user interface |
| FastAPI | Application hosting |
| Uvicorn | Web server |
| Requests | HTTP API communication |
| Git and GitHub | Version control |

## System Architecture

User → Gradio Interface → Python Backend hosted by FastAPI → Ollama API → Qwen2.5-Coder 3B → Generated Response

## Model Configuration

- Model: Qwen2.5-Coder 3B
- Parameters: Approximately 3 billion
- Model size: 1.9 GB
- Default temperature: 0.1
- Maximum generated tokens: 1024
- Ollama endpoint: http://localhost:11434/api/generate

## Supported Programming Languages

- Python
- Java
- C++
- JavaScript
- C
- SQL

## Installation and Setup

### 1. Install Ollama

Download Ollama from https://ollama.com/download.

### 2. Download the AI Model

```bash
ollama pull qwen2.5-coder:3b
```

### 3. Clone the Repository

```bash
git clone https://github.com/SinonHacke/Local_AI_Coding_Assistant.git
cd Local_AI_Coding_Assistant
```

### 4. Create a Virtual Environment

```powershell
py -3.10 -m venv .venv
```

### 5. Activate the Virtual Environment

```powershell
.\.venv\Scripts\Activate.ps1
```

### 6. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## Running the Application

Ensure Ollama is running and execute:

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open the following URL in your browser:

http://127.0.0.1:8000

## Testing the Model

To test communication between Python and Ollama:

```bash
python test.py
```

## Example Prompt

Write a Python function to check whether a number is prime. Include an example and explain the code.

## Performance Results

The following results were recorded during local testing