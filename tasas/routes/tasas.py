from fastapi import APIRouter, Depends, HTTPException, Query
from tasas.service.tasas_service import fetch_tasas

# from indices.models.indice import Indices
router = APIRouter()

@router.get("/tasas")
async def tasas():
    return await fetch_tasas()
