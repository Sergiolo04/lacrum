"""Tres herramientas de juguete y su descripción para el modelo (JSON Schema con Pydantic)."""

from decimal import Decimal
from typing import Any

from openai.types.chat import ChatCompletionToolParam
from pydantic import BaseModel, Field

PEDIDOS = {
    1023: {
        "cliente": "Ana Ruiz",
        "correo": "ana@example.com",
        "total": "45.90",
        "estado": "entregado",
    }
}


# --- Los formularios: qué argumentos necesita cada herramienta ---
class ArgsConsultarPedido(BaseModel):
    pedido_id: int = Field(description="Número de pedido")


class ArgsCalcularReembolso(BaseModel):
    pedido_id: int
    motivo: str = Field(description="roto, retraso u otro")


class ArgsEnviarCorreo(BaseModel):
    para: str = Field(description="Dirección de correo del destinatario")
    asunto: str
    cuerpo: str


# --- Las funciones: lo que se ejecuta de verdad ---
def consultar_pedido(args: ArgsConsultarPedido) -> dict[str, Any]:
    return PEDIDOS.get(args.pedido_id) or {"error": f"no existe el pedido {args.pedido_id}"}


def calcular_reembolso(args: ArgsCalcularReembolso) -> dict[str, Any]:
    if args.pedido_id not in PEDIDOS:
        return {"error": f"no existe el pedido {args.pedido_id}"}
    total = Decimal(PEDIDOS[args.pedido_id]["total"])
    importe = total if args.motivo == "roto" else total * Decimal("0.5")
    return {"pedido_id": args.pedido_id, "importe": f"{importe:.2f}", "moneda": "EUR"}


def enviar_correo(args: ArgsEnviarCorreo) -> dict[str, Any]:
    print(f"    [correo a {args.para}] {args.asunto}: {args.cuerpo}")  # solo imprime
    return {"enviado": True}


# nombre -> (formulario de argumentos, función, descripción que lee el modelo)
REGISTRO: dict[str, tuple[type[BaseModel], Any, str]] = {
    "consultar_pedido": (
        ArgsConsultarPedido,
        consultar_pedido,
        "Lee un pedido: cliente, correo, total y estado.",
    ),
    "calcular_reembolso": (
        ArgsCalcularReembolso,
        calcular_reembolso,
        "Calcula el reembolso de un pedido.",
    ),
    "enviar_correo": (ArgsEnviarCorreo, enviar_correo, "Envía un correo al cliente."),
}

# El catálogo que se le enseña al modelo
HERRAMIENTAS: list[ChatCompletionToolParam] = [
    {
        "type": "function",
        "function": {
            "name": nombre,
            "description": descripcion,
            "parameters": formulario.model_json_schema(),
        },
    }
    for nombre, (formulario, _, descripcion) in REGISTRO.items()
]
