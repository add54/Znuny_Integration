
import sys
from unittest.mock import MagicMock

# Mock ollama module before importing main
mock_ollama = MagicMock()
# Setup the structure expected by main.py: ollama.chat(model=..., messages=...) -> {'message': {'content': ...}}
mock_ollama.chat.return_value = {
    'message': {'content': 'This is a mocked response from the AI agent.'}
}
sys.modules['ollama'] = mock_ollama

import os
# Ensure ai-agent-service is in path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), 'ai-agent-service')))

import main
import uvicorn

if __name__ == "__main__":
    print("Starting Mocked Service on http://localhost:8000")
    uvicorn.run(main.app, host="127.0.0.1", port=8000)
