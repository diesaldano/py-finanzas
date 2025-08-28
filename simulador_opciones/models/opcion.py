from pydantic import BaseModel

class OpcionInput(BaseModel):
    tipo: str
    precio_actual: float
    strike: float
    prima: float
    contratos: int
    precio_minimo: int
    precio_maximo: int  
    incremento: int
    