from fastapi import APIRouter, Depends, HTTPException, Query
from indices.service.service_indices import fetch_inflation, fetch_inflation_interanual
from indices.service.service_indices import fetch_indice_uva, fetch_indice_riesgo_pais, fetch_indice_riesgo_pais_ultimo

# from indices.models.indice import Indices
router = APIRouter()

@router.get("/inflacion")
async def get_inflacion():
    return await fetch_inflation()

@router.get("/inflacion_interanual")
async def get_inflacion_interanual():
    return await fetch_inflation_interanual()

@router.get("/indice_uva")
async def get_indice_uva():
    return await fetch_indice_uva()

@router.get("/indice_riesgo_pais")
async def get_indice_riesgo_pais():
    return await fetch_indice_riesgo_pais()

@router.get("/indice_riesgo_pais_ultimo")
async def get_indice_riesgo_pais_ultimo():
    return await fetch_indice_riesgo_pais_ultimo()