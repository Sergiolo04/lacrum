# P03 · LangGraph básico

## Objetivo

Construir un grafo con LangGraph que combine la interpretación de
peticiones mediante un LLM con decisiones deterministas programadas
en Python, utilizando un umbral de aprobación de 500 €.

## Cómo ejecutarlo

Desde `prototipos/p03-langgraph-basico`, con LiteLLM en ejecución:

```powershell
uv run --env-file ../.env.prototipos python main.py
```

El reembolso de 45,90 € debe aceptarse automáticamente y el de
750 € debe escalarse a un aprobador.

Para comprobar la lógica sin consultar al LLM:

```powershell
uv run python sin_llm.py
```

Para generar el diagrama Mermaid:

```powershell
uv run --env-file ../.env.prototipos python main.py --mermaid
```

## Qué he aprendido

- LangGraph coordina la ejecución de nodos mediante aristas y
  mantiene un estado compartido que se actualiza durante el recorrido.
- LangChain permite combinar prompts y modelos mediante cadenas
  de ejecución con salida estructurada.
- Las decisiones de negocio pueden ser deterministas e independientes
  del LLM.
- La inyección de dependencias permite comprobar el grafo con un
  extractor falso, sin consumir tokens.
- Los reembolsos sin importe deben escalarse, en lugar de aceptarse
  automáticamente.

## Qué usaré en Lacrum

- F6: reglas deterministas y políticas de autorización en
  `aplicaciones/pasarela/src/pasarela/politicas.py`.
- F8: escalado de operaciones que requieren aprobación humana.
- F9: orquestación de agentes mediante LangGraph, estados
  compartidos y transiciones condicionales.
- F11: pruebas reproducibles mediante componentes simulados
  para TxBench.
