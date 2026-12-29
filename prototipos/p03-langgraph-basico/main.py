"""Ejecuta el grafo de P3 con el LLM real e imprime el diagrama Mermaid."""

import os
import sys
from typing import cast

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import Runnable
from langchain_openai import ChatOpenAI
from pydantic import SecretStr

from grafo import construir_grafo
from modelos import SolicitudReembolso

SISTEMA = (
    "Extrae la solicitud de reembolso de un mensaje de atención al cliente. "
    "No inventes datos: usa null en el importe si falta."
)

llm = ChatOpenAI(
    base_url=os.environ["LITELLM_URL"],
    api_key=SecretStr(os.environ["LITELLM_MASTER_KEY"]),
    model=os.environ["LACRUM_MODELO"],
    temperature=0,
)
prompt = ChatPromptTemplate.from_messages([("system", SISTEMA), ("human", "{texto}")])
cadena = prompt | llm.with_structured_output(SolicitudReembolso, method="json_schema")
# cast no hace nada al ejecutar: solo le dice a Pyright qué entra y qué sale de la cadena
extractor = cast("Runnable[str, SolicitudReembolso]", cadena)
grafo = construir_grafo(extractor)

if __name__ == "__main__":
    if sys.argv[1:] == ["--mermaid"]:
        print(grafo.get_graph().draw_mermaid())
    else:
        for texto in ["Devuélvele 45,90 € del pedido 1023", "Reembolsa 750 € del pedido 1050"]:
            print(grafo.invoke({"texto": texto}))
