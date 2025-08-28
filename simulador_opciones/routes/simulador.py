from fastapi import APIRouter
from simulador_opciones.services.calculos import simular_opcion
from simulador_opciones.models.opcion import OpcionInput

router = APIRouter()

@router.post("/")
def simular(input_data: OpcionInput):
    return simular_opcion(input_data)