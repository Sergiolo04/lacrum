"""P3: estado tipado, nodos que devuelven solo lo que cambian y una arista condicional."""

from decimal import Decimal
from typing import Literal, TypedDict

from langchain_core.runnables import Runnable
from langgraph.graph import END, START, StateGraph

from modelos import SolicitudReembolso

UMBRAL_APROBACION = Decimal("500.00")


class EstadoReembolso(TypedDict, total=False):
    texto: str  # entrada
    solicitud: SolicitudReembolso  # lo rellena interpretar
    decision: Literal["reembolso_automatico", "escalar"]  # lo rellena decidir
    respuesta: str  # lo rellenan escalar / responder


def construir_grafo(extractor: Runnable[str, SolicitudReembolso]):
    def interpretar(state: EstadoReembolso) -> EstadoReembolso:
        return {"solicitud": extractor.invoke(state["texto"])}

    def decidir(state: EstadoReembolso) -> EstadoReembolso:
        importe = state["solicitud"].importe_decimal()
        # Sin importe no se puede reembolsar solo: también lo ve una persona
        if importe is None or importe > UMBRAL_APROBACION:
            return {"decision": "escalar"}
        return {"decision": "reembolso_automatico"}

    def elegir_ruta(state: EstadoReembolso) -> Literal["escalar", "responder"]:
        return "escalar" if state["decision"] == "escalar" else "responder"

    def escalar(state: EstadoReembolso) -> EstadoReembolso:
        return {"respuesta": f"Pedido {state['solicitud'].pedido_id}: enviado a un aprobador."}

    def responder(state: EstadoReembolso) -> EstadoReembolso:
        if "respuesta" in state:
            return {}  # escalar ya escribió la respuesta: no cambia nada
        s = state["solicitud"]
        return {"respuesta": f"Reembolso de {s.importe} EUR del pedido {s.pedido_id} aceptado."}

    g = StateGraph(EstadoReembolso)
    g.add_node("interpretar", interpretar)
    g.add_node("decidir", decidir)
    g.add_node("escalar", escalar)
    g.add_node("responder", responder)

    g.add_edge(START, "interpretar")
    g.add_edge("interpretar", "decidir")
    g.add_conditional_edges("decidir", elegir_ruta)  # el tipo de retorno dibuja las ramas
    g.add_edge("escalar", "responder")
    g.add_edge("responder", END)
    return g.compile()
