"""FastAPI service for VoiceGuard."""
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List
from .policy_checker import audit_conversation
from .audit_logger import initialize_db, save_audit, list_audits

app = FastAPI(title="VoiceGuard API", version="1.0.0")

class Message(BaseModel):
    role: str
    content: str

class Conversation(BaseModel):
    conversation_id: str = "sample"
    messages: List[Message] = Field(default_factory=list)

@app.on_event("startup")
def startup():
    initialize_db()

@app.get("/health")
def health():
    return {"status": "ok", "service": "voiceguard"}

@app.post("/audit")
def audit(payload: Conversation):
    try:
        result = audit_conversation(payload.model_dump())
        save_audit(result)
        return result
    except (ValueError, AssertionError) as exc:
        raise HTTPException(status_code=422, detail=str(exc))

@app.post("/audit/batch")
def audit_batch(conversations: List[Conversation]):
    results = []
    for conversation in conversations:
        result = audit_conversation(conversation.model_dump())
        save_audit(result)
        results.append(result)
    return {"processed": len(results), "results": results}

@app.get("/audits")
def audits(limit: int = 100):
    if limit < 1 or limit > 1000:
        raise HTTPException(status_code=400, detail="limit must be between 1 and 1000")
    return {"audits": list_audits(limit)}
