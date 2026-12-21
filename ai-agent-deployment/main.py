from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from agent import agent
from schemas import ChatRequest, ChatResponse

from contextlib import asynccontextmanager
import httpx

@asynccontextmanager
async def lifespan(app: FastAPI):
     
     print(" Application is starting...")
     yield
     print(" Application is shutting down...")

app = FastAPI(
    title="AI Agent API",
    version = "1.0.0",
    lifespan=lifespan
)

@app.get("/reday")
async def ready():
    try:
        async with httpx.AsyncClient() as client:
            response = await client.get(
                "http://localhost:11434/api/tags", 
                timeout=5)
            if response.status_code == 200:
                return {"status": "ready"}
            return {"status": "not ready"}
        
    except Exception:
        return {"status": "not ready"}

@app.post(
        "/chat",
        response_model=ChatResponse,  
        )

async def chat (request: ChatRequest):
    try:
        result = await agent.ainvoke(
        {
            "messages": [
                {
                    "role" : "user",
                    "content": request.message
                }
            ]
        }
    )
        answer = result["messages"][-1].content
        return ChatResponse(
            answer=answer
        )
    except Exception as e:
        print(f"Agent execution failed: {e}")

        raise HTTPException (
            status_code=500, 
            detail="Agent execution failed"
            )