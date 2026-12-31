from fastapi import FastAPI, Header, HTTPException
from pydantic import BaseModel
from transformers import pipeline

# Your own key for this API. Use the same value in Postman.
API_KEY = "lab-exam-key-123"

pipe = pipeline("text-generation",
                model="HuggingFaceTB/SmolLM2-360M-Instruct")
app = FastAPI()


class Req(BaseModel):
    prompt: str


@app.post("/generate")
def generate(req: Req, authorization: str = Header(None)):
    if authorization != f"Bearer {API_KEY}":
        raise HTTPException(401, "Invalid API key")
    out = pipe([{"role": "user", "content": req.prompt}],
               max_new_tokens=600)
    return {"reply": out[0]["generated_text"][-1]["content"]}
