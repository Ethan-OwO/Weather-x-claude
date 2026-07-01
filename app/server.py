import httpx
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from app.services.tool_agent import tool_call_loop

app = FastAPI()


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    reply: str


@app.get("/health")
def health() -> dict:
    return {"status": "ok"}


@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest) -> ChatResponse:
    try:
        reply = tool_call_loop(request.message)
        return ChatResponse(reply=reply)
    except httpx.TimeoutException:
        raise HTTPException(status_code=503, detail="LLM service timeout")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
