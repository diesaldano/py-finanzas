# from indices.models.indice import IndicesInput
import httpx
import certifi
import ssl
from fastapi import HTTPException

async def fetch_inflation():
    try:
        ssl_context = ssl.create_default_context(cafile=certifi.where())
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE

        async with httpx.AsyncClient(verify=ssl_context) as client:
            response = await client.get(    "https://api.argentinadatos.com/v1/finanzas/indices/inflacion/")
            response.raise_for_status()
            return response.json()
    except httpx.HTTPError as e:
        print("Error en fetch_indices:", str(e))
        raise HTTPException(status_code=404, detail="Error al obtener los índices")
    
async def fetch_inflation_interanual():
    try:
        ssl_context = ssl.create_default_context(cafile=certifi.where())
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE

        async with httpx.AsyncClient(verify=ssl_context) as client:
            response = await client.get('https://api.argentinadatos.com/v1/finanzas/indices/inflacionInteranual/')
            response.raise_for_status()
            return response.json()
    except httpx.HTTPError as e:
        print("Error en fetch_indices:", str(e))
        raise HTTPException(status_code=404, detail="Error al obtener los índices")
    
async def fetch_indice_uva():
    try:
        ssl_context = ssl.create_default_context(cafile=certifi.where())
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE

        async with httpx.AsyncClient(verify=ssl_context) as client:
            response = await client.get('https://api.argentinadatos.com/v1/finanzas/indices/uva/')
            response.raise_for_status()
            return response.json()
    except httpx.HTTPError as e:
        print("Error en fetch_indices:", str(e))
        raise HTTPException(status_code=404, detail="Error al obtener los índices") 

async def fetch_indice_riesgo_pais():
    try:
        ssl_context = ssl.create_default_context(cafile=certifi.where())
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE

        async with httpx.AsyncClient(verify=ssl_context) as client:
            response = await client.get('https://api.argentinadatos.com/v1/finanzas/indices/riesgo-pais/')
            response.raise_for_status()
            return response.json()
    except httpx.HTTPError as e:
        print("Error en fetch_indices:", str(e))
        raise HTTPException(status_code=404, detail="Error al obtener el último índice de riesgo país")
    
async def fetch_indice_riesgo_pais_ultimo():
    try:
        ssl_context = ssl.create_default_context(cafile=certifi.where())
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE

        async with httpx.AsyncClient(verify=ssl_context) as client:
            response = await client.get('https://api.argentinadatos.com/v1/finanzas/indices/riesgo-pais/ultimo/')
            response.raise_for_status()
            return response.json()
    except httpx.HTTPError as e:
        print("Error en fetch_indices:", str(e))
        raise HTTPException(status_code=404, detail="Error al obtener el último índice de riesgo país")