from fastapi import FastAPI, Form
import requests

app = FastAPI()

@app.post("/analyze/")
def analyze_sentiment(text: str = Form(...)):
    prompt = f"What is the sentiment of this text? Respond with Positive, Negative, or Neutral:\n\n{text}"
    
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": "mistral", "prompt": prompt, "stream": False}
        )
        response.raise_for_status()
        result = response.json()
        return {"sentiment": result.get("response", "").strip()}
    except requests.RequestException as e:
        return {"error": f"Request failed: {str(e)}"}
    except ValueError:
        return {"error": "Invalid JSON response from model"}