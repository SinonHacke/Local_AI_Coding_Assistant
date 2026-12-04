
import gradio as gr
import requests
from fastapi import FastAPI

# 1. Ollama configuration
OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5-coder:3b"


# 2. Function to generate AI responses
def generate_code(prompt, language, task, temperature):

    if not prompt.strip():
        return "Please enter a prompt.", "-", "-"

    full_prompt = f"""
    You are a professional coding assistant.
    Programming language: {language}
    Task: {task}

    User request:
    {prompt}

    Provide correct code and a clear explanation.
    """

    data = {
        "model": MODEL_NAME,
        "prompt": full_prompt,
        "stream": False,
        "options": {
            "temperature": temperature,
            "num_predict": 1024
        }
    }

    try:
        # Send request to Ollama
        response = requests.post(
            OLLAMA_URL,
            json=data,
            timeout=180
        )

        response.raise_for_status()
        result = response.json()

        # Extract generated response
        generated_text = result.get(
            "response", "No response generated."
        )

        # Calculate performance metrics
        execution_time = (
            result.get("total_duration", 0) / 1e9
        )

        tokens = result.get("eval_count", 0)

        return (
            generated_text,
            f"{execution_time:.2f} seconds",
            str(tokens)
        )

    except requests.exceptions.ConnectionError:
        return "Error: Ollama is not running.", "-", "-"

    except requests.exceptions.Timeout:
        return "Error: Request timed out.", "-", "-"

    except Exception as e:
        return f"Error: {str(e)}", "-", "-"


# 3. Create Gradio interface
with gr.Blocks() as gui:

    gr.Markdown("# Local AI Coding Assistant")
    gr.Markdown(
        "Powered by Qwen2.5-Coder 3B and Ollama. "
        "Generate, explain, debug and optimize code locally."
    )

    with gr.Row():

        language = gr.Dropdown(
            choices=[
                "Python",
                "Java",
                "C++",
                "JavaScript",
                "C",
                "SQL"
            ],
            value="Python",
            label="Programming Language"
        )

        task = gr.Dropdown(
            choices=[
                "Generate Code",
                "Explain Code",
                "Debug Code",
                "Optimize Code"
            ],
            value="Generate Code",
            label="Select Task"
        )

    prompt = gr.Textbox(
        label="Your Prompt",
        placeholder="Write a Python function...",
        lines=6
    )

    temperature = gr.Slider(
        minimum=0.0,
        maximum=1.0,
        value=0.1,
        step=0.1,
        label="Temperature"
    )

    generate_button = gr.Button(
        "Generate Response",
        variant="primary"
    )

    gr.Markdown("## Generated Response")

    output = gr.Markdown()

    with gr.Row():

        execution_time = gr.Textbox(
            label="Execution Time",
            interactive=False
        )

        generated_tokens = gr.Textbox(
            label="Generated Tokens",
            interactive=False
        )

    # Connect button to backend function
    generate_button.click(
        fn=generate_code,
        inputs=[
            prompt,
            language,
            task,
            temperature
        ],
        outputs=[
            output,
            execution_time,
            generated_tokens
        ]
    )


# 4. Create FastAPI application
app = FastAPI(
    title="Local AI Coding Assistant",
    description="Local LLM serving using Ollama and Gradio",
    version="1.0"
)

# 5. Mount Gradio into FastAPI
app = gr.mount_gradio_app(
    app,
    gui,
    path="/"
)
