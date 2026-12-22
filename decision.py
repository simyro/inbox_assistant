import requests

URL = "http://localhost:11434/v1/systemone"
MODEL = "nemotron-3.5-decision:8b"

def ask(state, questions):
    """Send state and questions to the decision model and get the answers back"""
    response = requests.post(
        URL,
        json={
            "model": MODEL, 
            "state": state, 
            "questions": questions
        },
        timeout=300, 
    )
    
    response.raise_for_status()
    
    return response.json()["answers"]
