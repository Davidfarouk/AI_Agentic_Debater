"""Quick script to check available Ollama models."""
import requests
import json

try:
    response = requests.get("http://localhost:11434/api/tags", timeout=5)
    if response.status_code == 200:
        data = response.json()
        models = [model['name'] for model in data.get('models', [])]
        print("Available Ollama models:")
        for model in models:
            print(f"  - {model}")
        if not models:
            print("  No models found. Pull a model with: ollama pull llama3.2")
    else:
        print(f"Error: {response.status_code}")
except requests.exceptions.ConnectionError:
    print("Error: Could not connect to Ollama.")
    print("Make sure Ollama is running: ollama serve")
except Exception as e:
    print(f"Error: {e}")

