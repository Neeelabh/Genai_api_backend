# app/api/routes_data.py
from fastapi import APIRouter
from ..services.data_service import get_stock_quote

router = APIRouter(prefix="/data")

@router.get("/quote/{symbol}")
def quote(symbol: str):
    return get_stock_quote(symbol)
