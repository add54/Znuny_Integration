
import sys
import os
from unittest.mock import MagicMock

# Add module to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../ai-agent-service')))

# Mock ollama BEFORE importing main
if 'ollama' not in sys.modules:
    sys.modules['ollama'] = MagicMock()

# Also mock it if it was already imported (reload logic is complex so just patching sys.modules is usually best before import)
# But we need to ensure main.py uses this mock.
# Assuming main.py is not yet imported.

import main
from fastapi.testclient import TestClient

client = TestClient(main.app)

def test_match_and_score():
    # Setup mock data structure identical to what main.py expects
    payload = {
        "jobs": [
            {
                "title": "Software Engineer",
                "company": "TechCorp",
                "description": "We need Python, AWS, Docker skills.",
                "salary": "€60000",
                "languages": ["English"],
                "remote": True
            },
            {
                "title": "Chef",
                "company": "Resto",
                "description": "Cooking",
                "salary": "€30000",
                "languages": ["French"],
                "remote": False
            }
        ],
        "candidate_profile": {
            "skills": ["Python", "AWS", "Docker"],
            "languages": ["English", "French"],
            "experience": 5
        }
    }
    
    response = client.post("/match-and-score", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "scored_jobs" in data
    assert len(data["scored_jobs"]) == 2
    # Expect high score for first job
    top_job = data["scored_jobs"][0]
    assert top_job["company"] == "TechCorp"
    # Tech (35) + Salary (20) + Remote (15) + Lang (partial/full)
    # It should definitely be higher than the Chef job.
    assert top_job["score"] > 30

def test_generate_application():
    # Mock the ollama.chat return value
    # main.ollama is the module. 
    # We need to ensure the mock configured on sys.modules flows through.
    
    mock_response = {
        'message': {'content': 'Generated mock content'}
    }
    main.ollama.chat.return_value = mock_response

    payload = {
        "job": {
            "title": "Senior Dev",
            "company": "LuxBank",
            "description": "Java, Spring needed.",
            "language": "English"
        },
        "candidate_profile": {
            "experience": 10,
            "skills": ["Java", "Spring"],
            "summary": "Expert dev"
        }
    }
    
    response = client.post("/generate-application", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["motivation_letter"] == "Generated mock content"
    assert data["tailored_summary"] == "Generated mock content"
    assert data["application_ready"] is True

if __name__ == "__main__":
    # verification run
    print("Running manual tests...")
    test_match_and_score()
    print("test_match_and_score passed!")
    test_generate_application()
    print("test_generate_application passed!")
