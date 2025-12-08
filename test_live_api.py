
import requests
import time
import sys

def wait_for_service(url, timeout=10):
    start = time.time()
    while time.time() - start < timeout:
        try:
            # Main endpoint isn't root, so we check docs or just connect
            requests.get(f"{url}/docs")
            return True
        except requests.exceptions.ConnectionError:
            time.sleep(1)
    return False

def test_match_and_score():
    print("Testing /match-and-score...")
    url = "http://localhost:8000/match-and-score"
    payload = {
        "jobs": [
            {
                "title": "Senior Python Developer",
                "company": "LuxTech",
                "description": "Looking for Python expert with AWS.",
                "salary": "€75000",
                "languages": ["English"],
                "remote": True
            },
            {
                "title": "Junior Java",
                "company": "LowPay",
                "description": "Java entry level",
                "salary": "€40000",
                "languages": ["French"],
                "remote": False
            }
        ],
        "candidate_profile": {
            "skills": ["Python", "AWS", "Django"],
            "languages": ["English"],
            "experience": 5
        }
    }
    
    resp = requests.post(url, json=payload)
    if resp.status_code != 200:
        print(f"FAILED: Status {resp.status_code}")
        print(resp.text)
        sys.exit(1)
        
    data = resp.json()
    scored = data.get("scored_jobs", [])
    if not scored:
        print("FAILED: No scored jobs returned")
        sys.exit(1)
        
    top_job = scored[0]
    if top_job["company"] != "LuxTech":
        print(f"FAILED: Expected LuxTech to be top, got {top_job['company']}")
        sys.exit(1)
        
    print(f"PASSED: Top match score: {top_job['score']}")

def test_generate_application():
    print("Testing /generate-application...")
    url = "http://localhost:8000/generate-application"
    payload = {
        "job": {
            "title": "CEO",
            "company": "BigCorp",
            "description": "Run the company",
            "language": "English"
        },
        "candidate_profile": {
            "experience": 20,
            "skills": ["Leadership"],
            "summary": "Born leader"
        }
    }
    
    resp = requests.post(url, json=payload)
    if resp.status_code != 200:
        print(f"FAILED: Status {resp.status_code}")
        print(resp.text)
        sys.exit(1)
        
    data = resp.json()
    if data["motivation_letter"] != "This is a mocked response from the AI agent.":
        print("FAILED: Mock response not received")
        print(data)
        sys.exit(1)
        
    print("PASSED: Generated application received")

if __name__ == "__main__":
    base_url = "http://localhost:8000"
    if not wait_for_service(base_url):
        print("Service did not start in time")
        sys.exit(1)
        
    test_match_and_score()
    test_generate_application()
    print("ALL TESTS PASSED")
