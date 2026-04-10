# backend/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from models import ChatRequest, ChatResponse
from claude import ask_claude
import uuid

app = FastAPI(title="Federal Contract Intelligence API")

# Allow React frontend to talk to this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Store conversation history per session
conversations = {}

@app.get("/")
def root():
    return {"status": "Federal Contract Intelligence API is running"}

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    try:
        # Get or create conversation
        conv_id = request.conversation_id or str(uuid.uuid4())
        history = conversations.get(conv_id, [])

        # Get response from Claude
        response_text = ask_claude(request.message, history)

        # Update conversation history
        history.append({"role": "user", "content": request.message})
        history.append({"role": "assistant", "content": response_text})
        conversations[conv_id] = history

        return ChatResponse(
            response=response_text,
            conversation_id=conv_id
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/stats")
def get_stats():
    from query import get_summary_stats
    return get_summary_stats()

@app.delete("/conversation/{conv_id}")
def clear_conversation(conv_id: str):
    if conv_id in conversations:
        del conversations[conv_id]
    return {"status": "cleared"}