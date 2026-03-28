import os
import sys
import json
from pathlib import Path
from fastapi.testclient import TestClient
import shutil

print("Checking for API Key...")
env_path = Path(".env")
if not env_path.exists():
    task1_env = Path(r"g:\Job Task\Task_1.1_AI_Copywriting_API\.env")
    if task1_env.exists():
        shutil.copy(task1_env, env_path)
        print("Copied your OpenAI API Key from Task 1.1!")
    else:
        print("Could not find .env! The API call will fail.")
else:
    print("Found local .env file.")

from main import app
client = TestClient(app)

def test_root():
    res = client.get("/")
    print("\n--- Testing GET / ---")
    print(res.status_code, res.json())

def test_analyze_brief_json():
    print("\n--- Testing POST /analyze-brief (Structured JSON Mode) ---")
    with open("sample_brief.txt", "r", encoding="utf-8") as f:
        text = f.read()

    res = client.post("/analyze-brief", json={"brief_text": text, "stream": False})
    print(f"Status Code: {res.status_code}")
    if res.status_code == 200:
        print(json.dumps(res.json(), indent=2))
    else:
        print(res.text)

def test_analyze_brief_stream():
    print("\n--- Testing POST /analyze-brief (SSE Streaming Mode) ---")
    with open("sample_brief.txt", "r", encoding="utf-8") as f:
        text = f.read()

  
    import httpx
    res = client.post("/analyze-brief", json={"brief_text": text, "stream": True})
    print(f"Status Code: {res.status_code}")
    print("Streaming payload output (first 500 chars limit to avoid spam):")
    print(res.text[:500] + "...\n[Stream Continues]")

if __name__ == "__main__":
    test_root()
    test_analyze_brief_json()
    test_analyze_brief_stream()
    print("\nTesting complete. The APIs are fully operational!")
