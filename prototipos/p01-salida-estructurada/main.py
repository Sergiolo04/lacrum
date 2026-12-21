"""P1: extrae SolicitudReembolso de 10 frases con salida estructurada y la valida."""

import os

from openai import OpenAI
from pydantic import ValidationError

from modelos import SolicitudReembolso

SISTEMA = (
    "Extraes solicitudes de reembolso de mensajes de atención al cliente en castellano. "
    "No inventes datos: si un campo no está en el mensaje, usa null."
)

FRASES = [
    "Devuélvele 45,90 € del pedido 1023, llegó roto",
    "El cliente del pedido 1024 quiere que le reembolsemos 120 euros porque no le gusta",
    "Pedido 1031: devolución de 18.5 €, talla equivocada",
    "Reembolsa el pedido 1040, llegó tarde",  # sin importe
    "Hay que abonar mil doscientos euros del pedido 1050 por avería",
    "pedido nº 1060 → 7,00€ de gastos de envío cobrados dos veces",
    "Devuelve 45.90 del 1023 y 10 del 1024",  # dos pedidos: ¿qué hace?
    "Me han pedido un reembolso pero no sé de qué pedido",  # sin pedido
    "Refund 99.99 EUR for order 1070, wrong colour",
    "Pedido 1080, 0,50 € de diferencia en el precio",
]

cliente = OpenAI(base_url=os.environ["LITELLM_URL"], api_key=os.environ["LITELLM_MASTER_KEY"])
MODELO = os.environ["LACRUM_MODELO"]  # un alias de config/litellm.yaml, no un modelo concreto


def extraer(texto: str) -> SolicitudReembolso:
    respuesta = cliente.chat.completions.parse(
        model=MODELO,
        messages=[{"role": "system", "content": SISTEMA}, {"role": "user", "content": texto}],
        response_format=SolicitudReembolso,  # el SDK genera el JSON Schema y valida la respuesta
        temperature=0,
    )
    mensaje = respuesta.choices[0].message
    if mensaje.parsed is None:
        raise ValueError(f"sin salida estructurada (refusal={mensaje.refusal!r})")
    return mensaje.parsed


def main() -> None:
    validas = 0
    for texto in FRASES:
        try:
            solicitud = extraer(texto)
            validas += 1
            print(f"OK     {texto!r}\n       -> {solicitud.model_dump()}")
        except (ValidationError, ValueError) as exc:
            print(f"FALLO  {texto!r}\n       -> {exc}")
    print(f"\n{validas}/{len(FRASES)} respuestas válidas con el alias {MODELO!r}")


if __name__ == "__main__":
    main()
