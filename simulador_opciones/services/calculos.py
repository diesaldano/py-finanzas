from simulador_opciones.models.opcion import OpcionInput

def simular_opcion(data: OpcionInput):
    resultados = []
    for precio in range(data.precio_minimo, data.precio_maximo + 1, data.incremento):
        if data.tipo.lower() == "call":
            ganancia_unitaria = max(0,  precio - data.strike) - data.prima
            ganancia_maxima = max(0, precio - data.strike) - data.prima
            perdida_maxima = data.prima * 100 * data.contratos
        elif data.tipo.lower() == "put":
            ganancia_unitaria = max(0, data.strike - precio) - data.prima
            ganancia_maxima = data.strike - data.prima
            perdida_maxima = data.prima * 100 * data.contratos
        else: 
            return {"error": "Tipo de opcion invalido."}
        
        ganancia_total = ganancia_unitaria * 100 * data.contratos
        breakeven = data.strike + data.prima if data.tipo.lower() == "call" else data.strike - data.prima
        
        resultados.append({
            "precio_accion": precio,
            "ganancia": ganancia_total,
            "breakeven": breakeven,
            "ganancia_maxima": ganancia_maxima,
            "perdida_maxima": perdida_maxima
        })
    return resultados