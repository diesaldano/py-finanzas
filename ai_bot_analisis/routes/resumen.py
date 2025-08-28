from fastapi import APIRouter, HTTPException
from ai_bot_analisis.services.scraper import obtener_noticias
# from ai_bot_analisis.services.resumen import generar_resumen
# from ai_bot_analisis.services.notificador import enviar_notificacion
# from ai_bot_analisis.models.resumen_model import ResumenResponse

router = APIRouter()

# @router.get("/bot/informe-diario", response_model=[ResumenResponse])
@router.get("/bot/informe-diario", )
async def informe_diario():
    """
    Endpoint para obtener el informe diario del bot de análisis.
    """
    try:
        noticias = obtener_noticias()
        # resumen = generar_resumen(noticias)
        return noticias
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e), details="Error al generar el informe diario")
    