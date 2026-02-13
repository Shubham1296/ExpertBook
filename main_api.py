"""
FastAPI Backend for Task 1 & Task 2
Exposes REST API endpoints for name matching and recipe chatbot
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import uvicorn

from task1_name_matcher import NameMatcher
from task2_llm_chatbot import RecipeChatbot

# Initialize FastAPI app
app = FastAPI(
    title="Expert Book API",
    description="API for Name Matching and Recipe Chatbot",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize services
name_matcher = NameMatcher()
recipe_chatbot = None  # Lazy loading


# Request/Response Models
class NameMatchRequest(BaseModel):
    name: str
    top_k: Optional[int] = 5


class NameMatchResponse(BaseModel):
    query: str
    best_match: dict
    all_matches: List[dict]


class ChatRequest(BaseModel):
    message: str


class ChatResponse(BaseModel):
    user_input: str
    detected_ingredients: List[str]
    response: str
    recipes: List[dict]


# TASK 1 ENDPOINTS
@app.get("/")
async def root():
    """Root endpoint with API information"""
    return {
        "message": "Welcome to Expert Book API",
        "version": "1.0.0",
        "endpoints": {
            "task1": {
                "match_name": "/api/v1/match-name",
                "get_all_names": "/api/v1/names"
            },
            "task2": {
                "chat": "/api/v1/chat",
                "health": "/api/v1/health"
            }
        }
    }


@app.post("/api/v1/match-name", response_model=NameMatchResponse)
async def match_name(request: NameMatchRequest):
    """
    Find matching names from database

    Args:
        request: NameMatchRequest with name and optional top_k

    Returns:
        Best match and list of top matches with scores
    """
    try:
        # Get best match
        best_match = name_matcher.get_best_match(request.name)

        # Get top K matches
        all_matches = name_matcher.find_matches(request.name, top_k=request.top_k)

        return NameMatchResponse(
            query=request.name,
            best_match=best_match,
            all_matches=all_matches
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error matching name: {str(e)}")


@app.get("/api/v1/names")
async def get_all_names():
    """Get all names in the database"""
    try:
        names = name_matcher.get_all_names()
        return {
            "total_count": len(names),
            "names": names
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error fetching names: {str(e)}")


# TASK 2 ENDPOINTS
@app.post("/api/v1/chat", response_model=ChatResponse)
async def chat(request: ChatRequest):
    """
    Chat with recipe bot - get recipe suggestions based on ingredients

    Args:
        request: ChatRequest with user message

    Returns:
        Recipe suggestions and conversational response
    """
    global recipe_chatbot

    # Lazy load chatbot
    if recipe_chatbot is None:
        print("Initializing Recipe Chatbot...")
        recipe_chatbot = RecipeChatbot()

    try:
        result = recipe_chatbot.chat(request.message)

        return ChatResponse(
            user_input=result["user_input"],
            detected_ingredients=result["detected_ingredients"],
            response=result["response"],
            recipes=result["recipes"]
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing chat: {str(e)}")


@app.get("/api/v1/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "services": {
            "name_matcher": "active",
            "recipe_chatbot": "active" if recipe_chatbot else "not_loaded"
        }
    }


# Run server
if __name__ == "__main__":
    print("=" * 70)
    print("Starting Expert Book API Server")
    print("=" * 70)
    print("\nTask 1: Name Matching API - /api/v1/match-name")
    print("Task 2: Recipe Chatbot API - /api/v1/chat")
    print("\nAPI Documentation: http://localhost:8000/docs")
    print("=" * 70)
    print()

    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        log_level="info"
    )
