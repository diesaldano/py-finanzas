import httpx
import certifi
import ssl
from fastapi import HTTPException

async def fetch_tasas():
    try:
        ssl_context = ssl.create_default_context(cafile=certifi.where())
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE

        async with httpx.AsyncClient(verify=ssl_context) as client:
            response = await client.get("https://api.argentinadatos.com/v1/finanzas/tasas/plazoFijo/")
            response.raise_for_status()
            return response.json()
    except httpx.HTTPError as e:
        print("Error en fetch_indices:", str(e))
        raise HTTPException(status_code=404, detail="Error al obtener tasas")