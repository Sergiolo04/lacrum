"""P2: el bucle de tool calling escrito a mano (lo que LangGraph automatiza)."""

import json
import os
import sys
from typing import Any

from openai import OpenAI
from openai.types.chat import ChatCompletionMessageParam
from pydantic import ValidationError

from herramientas import HERRAMIENTAS, REGISTRO

MAX_ITERACIONES = 10
SISTEMA = "Eres un agente de atención al cliente. Usa las herramientas."
PETICION = "Reembolsa el pedido 1023, llegó roto, y avisa al cliente"

cliente = OpenAI(base_url=os.environ["LITELLM_URL"], api_key=os.environ["LITELLM_MASTER_KEY"])
MODELO = os.environ["LACRUM_MODELO"]


def ejecutar_herramienta(nombre: str, args_crudos: str) -> dict[str, Any]:
    """Los errores de validación no se lanzan: se devuelven para que el modelo los lea."""
    if nombre not in REGISTRO:
        return {"error": f"herramienta desconocida {nombre}"}
    formulario, funcion, _ = REGISTRO[nombre]
    try:
        args = formulario.model_validate_json(args_crudos)  # validar ANTES de ejecutar
    except ValidationError as exc:
        return {"error": "argumentos no válidos", "detalle": exc.errors(include_url=False)}
    return funcion(args)


def agente(texto_usuario: str) -> str:
    mensajes: list[ChatCompletionMessageParam] = [
        {"role": "system", "content": SISTEMA},
        {"role": "user", "content": texto_usuario},
    ]
    for i in range(1, MAX_ITERACIONES + 1):
        respuesta = cliente.chat.completions.create(
            model=MODELO,
            messages=mensajes,
            tools=HERRAMIENTAS,
            temperature=0,
            max_tokens=1024,
        )
        msj = respuesta.choices[0].message

        # Regla 1: si no pide herramientas, es la respuesta final
        if not msj.tool_calls:
            return msj.content or ""

        # Regla 2: primero se guarda la petición del modelo...
        llamadas = [c for c in msj.tool_calls if c.type == "function"]
        mensajes.append(
            {
                "role": "assistant",
                "content": msj.content,
                "tool_calls": [
                    {
                        "id": c.id,
                        "type": "function",
                        "function": {"name": c.function.name, "arguments": c.function.arguments},
                    }
                    for c in llamadas
                ],
            }
        )

        # Regla 3: ...y después un resultado por cada llamada, con su mismo id
        for llamada in llamadas:
            nombre, args = llamada.function.name, llamada.function.arguments
            resultado = ejecutar_herramienta(nombre, args)
            print(f"[{i}] {nombre}({args}) -> {resultado}")
            mensajes.append(
                {
                    "role": "tool",
                    "tool_call_id": llamada.id,
                    "content": json.dumps(resultado, ensure_ascii=False),
                }
            )

    # Regla 4: un tope, por si el modelo no deja de pedir herramientas
    raise RuntimeError(f"sin respuesta final tras {MAX_ITERACIONES} iteraciones")


if __name__ == "__main__":
    print(agente(sys.argv[1] if len(sys.argv) > 1 else PETICION))
