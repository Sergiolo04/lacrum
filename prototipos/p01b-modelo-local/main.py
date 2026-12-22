"""P1b: P1 + medida de tiempo, para comparar el modelo remoto y el local."""

import os
import statistics
import time

from openai import LengthFinishReasonError, OpenAI
from pydantic import ValidationError

from modelos import SolicitudReembolso

# SISTEMA y FRASES: copia literal de P1, para que la comparación sea justa.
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
    "Devuelve 45.90 del 1023 y 10 del 1024",  # dos pedidos
    "Me han pedido un reembolso pero no sé de qué pedido",  # sin pedido
    "Refund 99.99 EUR for order 1070, wrong colour",
    "Pedido 1080, 0,50 € de diferencia en el precio",
]

cliente = OpenAI(base_url=os.environ["LITELLM_URL"], api_key=os.environ["LITELLM_MASTER_KEY"])
MODELO = os.environ["LACRUM_MODELO"]


def main() -> None:
    validas = 0
    tiempos: list[float] = []
    for texto in FRASES:
        print(f"\n{texto!r}")
        inicio = time.perf_counter()
        try:
            respuesta = cliente.chat.completions.parse(
                model=MODELO,
                temperature=0,
                max_tokens=1024,  # sin tope, el modelo local puede no parar nunca
                response_format=SolicitudReembolso,
                messages=[
                    {"role": "system", "content": SISTEMA},
                    {"role": "user", "content": texto},
                ],
            )
            solicitud = respuesta.choices[0].message.parsed
            if solicitud is None:
                print("VACÍA")
            else:
                validas += 1
                print("OK    ", solicitud.model_dump())
        except ValidationError as exc:
            print("FALLO ", exc.errors()[0]["msg"])
        except LengthFinishReasonError:
            print("FALLO  cortado al llegar a 1024 tokens")
        finally:  # se ejecuta siempre: los fallos también cuentan en el tiempo
            tiempos.append(time.perf_counter() - inicio)
    print(f"\n| {MODELO} | {validas}/{len(FRASES)} | {statistics.mean(tiempos):.2f} s |")


if __name__ == "__main__":
    main()
