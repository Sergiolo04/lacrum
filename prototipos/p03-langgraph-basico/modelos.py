"""Lo que queremos que el modelo devuelva: un objeto validable, no texto libre."""

from decimal import Decimal
from typing import Annotated

from pydantic import BaseModel, ConfigDict, Field, StringConstraints

# DEFINIMOS UN TIPO DE DATOS PERSONALIZADO
# Solo aceptamos números con un punto y exactamente dos decimales
TextoImporte = Annotated[str, StringConstraints(pattern=r"^[0-9]{1,12}[.][0-9]{2}$")]


class SolicitudReembolso(BaseModel):
    model_config = ConfigDict(
        extra="forbid"
    )  # Si he definido 3 campos, no permito que aparezca un cuarto

    pedido_id: int = Field(description="Número de pedido que menciona el cliente, p. ej. 1023")
    importe: TextoImporte | None = Field(
        description="Reembolso en euros como texto con punto y dos decimales, p. ej. '45.90'. "
        "null si el mensaje no dice ningún importe."
    )
    motivo: str = Field(description="Por qué quiere el reembolso, en pocas palabras")

    def importe_decimal(self) -> Decimal | None:
        return None if self.importe is None else Decimal(self.importe)


# Ejemplo
# solicitud = SolicitudReembolso(
#    pedido_id=1023,
#    importe="45.90",
#    motivo="Producto roto"
# )
