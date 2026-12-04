
import requests

# 1. Ollama API endpoint
url = "http://localhost:11434/api/generate"

# 2. Configure the AI model
data = {
    "model": "qwen2.5-coder:3b",
    "prompt": "Write a Python function to calculate factorial and give an example.",
    "stream": False,
    "options": {
        "temperature": 0.1
    }
}

# 3. Send the request to Ollama
response = requests.post(url, json=data, timeout=180)

# 4. Check if the request succeeded
if response.status_code == 200:

    result = response.json()

    # Display the model name
    print("Model:", result["model"])

    # Display the generated code
    print("\nGenerated Response:\n")
    print(result["response"])

    # Display performance information
    print("\nExecution Time:",
          result["total_duration"] / 1e9, "seconds")

    print("Generated Tokens:", result["eval_count"])

else:
    print("Error:", response.status_code)
    print(response.text)
