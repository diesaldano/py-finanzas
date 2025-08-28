from simulador_opciones.models.dolar import DolarInput
from graficos.services.graficos import generar_graficos
import httpx
import certifi
import ssl
from fastapi import HTTPException

def calcular_dolar(data: DolarInput):
    tipo_operacion = data.tipo_operacion.lower()
    if tipo_operacion not in ["mep", "blue", "oficial"]:
        raise ValueError("Tipo de operación inválido. Debe ser 'mep', 'blue' u 'oficial'.")
    
    costo_ars = data.monto_usd * (data.precio_compra if data.precio_compra else 0)
    ganancia_ars = data.monto_usd * (data.precio_venta - data.precio_compra) if data.precio_compra and data.precio_venta else 0
    rendimiento = (ganancia_ars / costo_ars) * 100 if costo_ars else 0
    comision = 0.48 + 0.01

    rendimiento_anualizado = (
        ((1 + (rendimiento / 100)) ** (365 / data.dias) -1) * 100
        if rendimiento is not None and data.dias else None
    )
    rendimiento_anualizado = round(rendimiento_anualizado, 2) if rendimiento_anualizado else None
    
    resultado = {
        "tipo_operacion": tipo_operacion,
        "monto_usd": data.monto_usd,
        "precio_compra": data.precio_compra,
        "precio_venta": data.precio_venta,
        "costo_total_ars": costo_ars,
        "comision": comision
    }

    resultado["costo_total_ars"] = (
        data.monto_usd * data.precio_compra if data.precio_compra else None
    )
    resultado["ganancia_potencial_ars"] = (
        data.monto_usd * (data.precio_venta - data.precio_compra)
        if data.precio_compra and data.precio_venta else None
    )
    resultado["dias"] = data.dias
    resultado["rendimiento"] = (
        (resultado["ganancia_potencial_ars"] / resultado["costo_total_ars"]) * 100
        if resultado["costo_total_ars"] else None
    )

    rendimiento = round(rendimiento, 2) if rendimiento else None
    resultado["rendimiento_efectivo"] = rendimiento - comision
    return resultado

def dolar_escenario(data: DolarInput):
    base = data.precio_compra
    escenario = []
    comision_pct = 0.48 + 0.01

    for delta in range(-50, 100, 5):
        venta = base + delta
        costo =  data.monto_usd * base
        ganancia_bruta = data.monto_usd * (venta - base)
        rendimiento_bruto = (ganancia_bruta / costo) * 100 if costo else None

        if data.tipo_operacion == "mep":
            comision_ars = costo * (comision_pct / 100)
            ganancia_neta = ganancia_bruta - comision_ars
            rendimiento_neto = (ganancia_neta / costo) * 100 if costo else None
        else:
            comision_ars = 0
            ganancia_neta = ganancia_bruta
            rendimiento_neto = rendimiento_bruto

        escenario.append({
            "venta": venta,
            "costo_total_ars": round(costo, 2),
            "ganancia_potencial_ars": round(ganancia_bruta, 2),
            "ganancia_efectiva_ars": round(ganancia_neta, 2),
            "rendimiento": round(rendimiento_bruto, 2) if rendimiento_bruto else None,
            "rendimiento_efectivo": round(rendimiento_neto, 2),
            "comision": round(comision_ars, 2) if comision_ars else 0
        })

    generar_graficos(escenario, f"grafico_{data.tipo_operacion}.png")
    return escenario

async def fetch_cotizaciones():
    try:
        ssl_context = ssl.create_default_context(cafile=certifi.where())
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE

        async with httpx.AsyncClient(verify=ssl_context) as client:
            response = await client.get("https://dolarapi.com/v1/cotizaciones")
            response.raise_for_status()
            return response.json()
    except httpx.HTTPError as e:
        print("Error en fetch_cotizaciones:", str(e))
        raise HTTPException(status_code=404, detail="Error al obtener las cotizaciones")

async def fetch_dolares():
    try:
        ssl_context = ssl.create_default_context(cafile=certifi.where())
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE

        async with httpx.AsyncClient(verify=ssl_context) as client:
            response = await client.get("https://dolarapi.com/v1/dolares")
            response.raise_for_status()
            return response.json()
    except httpx.HTTPError as e:
        print("Error en fetch_dolares:", str(e))
        raise HTTPException(status_code=500, detail="Error al obtener los dólares")

async def fetch_historico(casa: str):
    try:
        ssl_context = ssl.create_default_context(cafile=certifi.where())
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE

        async with httpx.AsyncClient(verify=ssl_context) as client:
            url = f"https://api.argentinadatos.com/v1/cotizaciones/dolares/{casa}/"
            response = await client.get(url)    
            response.raise_for_status()
            return response.json()
    except httpx.HTTPError as e:
        print("Error en fetch_historico:", str(e))
        raise HTTPException(status_code=500, detail="Error al obtener el histórico")

async def fetch_dolar_por_fecha(casa: str, date: str):
    try:
        ssl_context = ssl.create_default_context(cafile=certifi.where())
        ssl_context.check_hostname = False
        ssl_context.verify_mode = ssl.CERT_NONE

        async with httpx.AsyncClient(verify=ssl_context) as client:
            url = f"https://api.argentinadatos.com/v1/cotizaciones/dolares/{casa}/{date}/"
            response = await client.get(url)
            response.raise_for_status()
            return response.json()
    except httpx.HTTPError as e:
        print("Error en fetch_dolar_por_fecha:", str(e))
        raise HTTPException(status_code=500, detail="Error al obtener el dólar para la fecha")
