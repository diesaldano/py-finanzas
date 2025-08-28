from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from simulador_opciones.routes.simulador import router as simulador_router
from simulador_opciones.routes.dolar import router as dolar_router
# from simulador_opciones.routes.graficos import router as graficos_router
from indices.routes.indices import router as indices_router
from tasas.routes.tasas import router as tasas_router
from ai_bot_analisis.routes.resumen import router as resumen



app = FastAPI(title="Simulador de opciones")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # o ["*"] para pruebas
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
# Incluir los routers
app.include_router(simulador_router, prefix="/api/simulator", tags=["Simulador de Opciones"])
app.include_router(dolar_router, prefix="/api/dolar", tags=["Dólar Simulator"])
# app.include_router(graficos_router, prefix="/api/graficos", tags=["Gráficos"])
app.include_router(indices_router, prefix="/api/indices", tags=["Indices"])
app.include_router(tasas_router, prefix="/api/tasas", tags=["Tasas de Interés"])
app.include_router(resumen, prefix="/api/ai_bot", tags=["AI Bot Análisis"])
                   