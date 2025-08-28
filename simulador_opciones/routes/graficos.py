from fastapi import APIRouter
from simulador_opciones.services.dolar_service import dolar_escenario, generar_grafico_dolar
router = APIRouter()

@router.post("/simular_dolar_grafico")
def simular_dolar_grafico(data):
    escenarios = dolar_escenario(data)
    nombre_archivo = f"dolar_escenario_{data.tipo_operacion}.png"
    ruta_grafico = generar_grafico_dolar(escenarios, nombre_archivo)
    return {"ruta_grafico": ruta_grafico}
