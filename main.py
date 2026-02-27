from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request
from pydantic import BaseModel
import requests

app = FastAPI()

templates = Jinja2Templates(directory="templates")

class CodeInput(BaseModel):
    code: str

GROQ_API_KEY = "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"

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})


@app.post("/analyze")
def analyze(data: CodeInput):

    prompt = f"""
You are an expert programmer.

Analyze the following code.

Rules:
1. Detect the programming language.
2. If the code has an error:
   - Show the error
   - Provide corrected code
   - Explain the error
3. If the code is correct:
   - Say "The code is correct"
   - Show the expected output
   - Explain what the code does

Code:
{data.code}
"""

    response = requests.post(
        "https://api.groq.com/openai/v1/chat/completions",
        headers={
            "Authorization": f"Bearer {GROQ_API_KEY}",
            "Content-Type": "application/json"
        },
        json={
            "model": "llama-3.1-8b-instant",
            "messages": [{"role": "user", "content": prompt}]
        }
    )

    result = response.json()

    if "choices" in result:
        return {"result": result["choices"][0]["message"]["content"]}
    else:
        return {"result": str(result)}