"""Ejecuta el grafo con un extractor falso: comprueba la lógica sin gastar tokens."""

from langchain_core.runnables import RunnableLambda

from grafo import construir_grafo
from modelos import SolicitudReembolso


def probar(importe: str | None) -> None:
    solicitud = SolicitudReembolso(pedido_id=1023, importe=importe, motivo="prueba")
    falso = RunnableLambda(lambda texto: solicitud)
    estado = construir_grafo(falso).invoke({"texto": "da igual"})
    print(importe, "->", estado["decision"], "|", estado["respuesta"])


if __name__ == "__main__":
    for importe in ["45.90", "500.00", "500.01", "750.00", None]:
        probar(importe)
