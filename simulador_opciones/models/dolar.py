from pydantic import BaseModel
from typing import Optional

class DolarInput(BaseModel):
    tipo_operacion: Optional[str] = None
    monto_usd: float
    precio_compra: Optional[float] = None
    precio_venta: Optional[float] = None
    dias: Optional[int] = None