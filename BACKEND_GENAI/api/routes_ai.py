# app/api/routes_ai.py
from fastapi import APIRouter
from ..services.ai_service import summarize_text

router = APIRouter(prefix="/ai")

@router.post("/summarize")
def summarize(payload: dict):
    return {"summary": summarize_text(payload["text"])}
from ..services.ai_service import generate_insights, answer_question
@router.post("/insights")
def insights(payload: dict):
    return {"insights": generate_insights(payload["data"])}

@router.post("/answer")
def answer(payload: dict):
    return {"answer": answer_question(payload["question"])}
from ..services.data_service import get_historical_data
@router.post("/historical")
def historical(payload: dict):
    return get_historical_data(payload["symbol"], payload["from_date"], payload["to_date"]) 
@router.get("/historical/{symbol}/{from_date}/{to_date}")
def historical_get(symbol: str, from_date: str, to_date: str):  
    return get_historical_data(symbol, from_date, to_date)      
# Added GET endpoint for historical data
# --- IGNORE ---


# app/api/routes_ai.py
from fastapi import APIRouter, WebSocket

router = APIRouter(prefix="/ai")

@router.websocket("/chat")
async def chat(websocket: WebSocket):
    await websocket.accept()
    user_msg = await websocket.receive_text()
    # stream tokens from AI here
    for token in ["Hello", " world", "!"]:
        await websocket.send_text(token)
    await websocket.close()
# WebSocket endpoint for real-time chat
# --- IGNORE ---