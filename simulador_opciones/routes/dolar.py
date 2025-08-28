from fastapi import APIRouter, Depends, HTTPException, Query
from simulador_opciones.services.dolar_service import calcular_dolar
from simulador_opciones.services.dolar_service import fetch_cotizaciones
from simulador_opciones.services.dolar_service import fetch_dolares
from simulador_opciones.services.dolar_service import fetch_historico, dolar_escenario
from simulador_opciones.services.dolar_service import fetch_dolar_por_fecha
from simulador_opciones.models.dolar import DolarInput
router = APIRouter()

@router.post("/")
def simular_dolar(data: DolarInput):
    return calcular_dolar(data)

@router.post("/escenario")
def simular_dolar_escenario(data: DolarInput):
    return dolar_escenario(data)

@router.get("/cotizaciones")
async def get_cotizaciones():
    return await fetch_cotizaciones()

@router.get("/dolares")
async def get_dolares():
    return await fetch_dolares()

@router.get("/historico")
async def get_historico(casa: str = Query(...)):
    if not casa:
        raise HTTPException(status_code=400, detail="Casa no proporcionada")
    return await fetch_historico(casa=casa)

@router.get("/dolar-date")
async def get_dolar_date(casa: str = Query(...), date: str = Query(...)):
    if not casa or not date:
        raise HTTPException(status_code=400, detail="Fecha o casa no proporcionada")
    return await fetch_dolar_por_fecha(casa, date)
