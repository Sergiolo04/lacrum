# P02 · Tool calling a mano

## Objetivo

Implementar manualmente el bucle de tool calling de un agente de IA,
permitiendo que un LLM seleccione herramientas, proponga sus argumentos,
reciba los resultados de su ejecución y decida cómo continuar.

Comprender el funcionamiento interno de un agente antes de utilizar
frameworks de orquestación como LangGraph.

## Cómo ejecutarlo

Desde la carpeta `prototipos/p02-herramientas-a-mano`, con LiteLLM
en ejecución:

```powershell
docker ps --filter name=f1-litellm
```

### Caso 1: reembolso de un pedido existente

```powershell
uv run --env-file ../.env.prototipos python main.py
```

El agente solicita calcular el reembolso y consultar el pedido 1023
en la primera iteración. En la segunda, utiliza los resultados para
redactar y simular el envío de un correo al cliente.

Finalmente, devuelve una respuesta sin solicitar más herramientas.

### Caso 2: pedido inexistente

```powershell
uv run --env-file ../.env.prototipos python main.py "Reembolsa el pedido 9999 porque llegó roto"
```

Las herramientas devuelven un error indicando que el pedido no existe.
El agente interpreta los errores, detiene la operación y solicita
al usuario que compruebe el número de pedido.

### Caso 3: petición con información insuficiente

```powershell
uv run --env-file ../.env.prototipos python main.py "Reembolsa el pedido 9999"
```

El agente solicita al usuario el motivo del reembolso, en lugar de
inventarlo o ejecutar inmediatamente una herramienta.

### Caso 4: pregunta sin herramienta asociada

```powershell
uv run --env-file ../.env.prototipos python main.py "¿Qué horario tenéis?"
```

El modelo responde directamente sin utilizar herramientas, inventando
un horario de atención al cliente que no se encuentra en los datos
del prototipo.

### Caso 5: argumentos no válidos

```powershell
uv run --env-file ../.env.prototipos python -c "from main import ejecutar_herramienta; print(ejecutar_herramienta('consultar_pedido', '{}'))"
```

Pydantic detecta que falta el campo obligatorio `pedido_id`.
El ejecutor devuelve un diccionario de error sin ejecutar la herramienta.

### Resultados

| Prueba | Resultado | Observación |
|---|---|---|
| Pedido 1023 | Correcto | Tres herramientas ejecutadas en dos iteraciones, seguidas de una respuesta final. |
| Pedido 9999 con motivo | Correcto | Interpreta los errores y solicita verificar el pedido. |
| Pedido 9999 sin motivo | Solicita aclaración | Detecta que falta información necesaria. |
| Pregunta sobre el horario | Alucinación | Inventa información sin consultar herramientas. |
| Argumentos vacíos | Rechazado correctamente | Pydantic impide la ejecución. |

Todas las operaciones son simuladas. El prototipo no realiza
reembolsos reales ni envía correos electrónicos.

## Qué he aprendido

- El tool calling consiste en un bucle en el que el LLM solicita
  herramientas, Python valida y ejecuta sus argumentos, y los
  resultados se incorporan al historial para la siguiente consulta.

- El modelo puede solicitar varias herramientas en una misma
  iteración y decidir autónomamente su orden. En este experimento
  solicitó calcular el reembolso antes de consultar el pedido,
  sin que existiera un flujo de ejecución predefinido.

- El registro centralizado permite generar automáticamente el
  catálogo JSON Schema de herramientas, evitando duplicar código.
  Pydantic permite validar los argumentos antes de ejecutar
  las funciones.

- El agente es capaz de interpretar errores devueltos por las
  herramientas y adaptar su comportamiento. Ante un pedido
  inexistente, solicitó al usuario que verificase su identificador.

- La autonomía no garantiza la fiabilidad: el modelo inventó un
  horario de atención al cliente y afirmó haber realizado un
  reembolso y enviado un correo cuando las operaciones eran
  únicamente simuladas. Es necesario controlar tanto la ejecución
  de las herramientas como la veracidad de las respuestas finales.

## Qué usaré en Lacrum

- F6: validación de argumentos, comprobación de precondiciones
  y control de la ejecución de herramientas mediante la pasarela
  de gobierno.
  `aplicaciones/pasarela/src/pasarela/validacion.py`.

- F6: utilización de contratos y políticas para restringir
  las acciones que pueden realizar los agentes y evitar
  ejecuciones incorrectas o no autorizadas.

- F9: implementación de la estrategia E1 (`E1LlamadaDirecta`)
  mediante LangGraph, reutilizando el concepto de bucle de
  decisión, ejecución y realimentación.
  `aplicaciones/agentes/src/agentes/e1/`.

- F9: gestión del historial de mensajes y asociación de los
  resultados con sus llamadas mediante `tool_call_id`, incluyendo
  las operaciones pendientes de aprobación.

- F11 y F12: incorporación a TxBench de casos de prueba que
  permitan evaluar el comportamiento de los agentes ante errores,
  argumentos inválidos, información insuficiente y decisiones
  incorrectas.
