# P01 · Salida estructurada de un LLM validada con Pydantic

## Objetivo
Ensaya la pieza en la que se apoya todo Lacrum: que el modelo devuelva los argumentos de una acción
como un objeto con forma fija (`SolicitudReembolso`) en lugar de texto libre, y que se validen con
Pydantic antes de usarlos. Responde a una pregunta: ¿basta con que la respuesta tenga buena forma
para fiarse de ella?

## Cómo ejecutarlo
Necesita la centralita LiteLLM en marcha (contenedor `f1-litellm`, puerto 4000) con el alias `base`
definido en `config/litellm.yaml`.

```powershell
cd C:\dev\lacrum\prototipos\p01-salida-estructurada
uv run --env-file ../.env.prototipos python main.py
```

Imprime una línea `OK` o `FALLO` por cada una de las 10 frases, con el objeto extraído, y termina con
`10/10 respuestas válidas con el alias 'base'`.

## Qué he aprendido
- **Buena forma no es lo mismo que verdad.** Las 10 respuestas pasaron la validación, pero en la frase
  sin número de pedido el modelo se inventó `pedido_id: 0`. Como el campo era un `int` obligatorio,
  tenía que poner algo, y un 0 encaja perfectamente en el esquema.
- **Pierde información sin avisar.** En «Devuelve 45.90 del 1023 y 10 del 1024» se quedó con el primer
  pedido y descartó el segundo. Además, puso el texto `'null'` en `motivo` en vez de dejarlo vacío: se
  hizo un lío con la instrucción «usa null».
- **Normaliza bien los importes.** Pasó `45,90 €` a `"45.90"`, `18.5` a `"18.50"` y «mil doscientos euros»
  a `"1200.00"`, y entendió la frase en inglés. El patrón del campo `importe` (texto con punto y dos
  decimales) obliga a dar siempre el mismo formato.
- **Las `description` son instrucciones.** Viajan dentro del JSON Schema que recibe el modelo, así que
  cuentan tanto como el mensaje de sistema.

## Qué usaré en Lacrum
- Importes como texto con dos decimales que se convierten a `Decimal`, nunca a `float`: argumentos de
  todas las herramientas y `ModeloLacrum` (F3–F4).
- `extra="forbid"` y campos obligatorios aunque admitan `null`, para que el modelo no invente campos ni
  se calle (F4).
- Validar antes de ejecutar, y además comprobar las precondiciones (que el pedido exista), porque la
  forma correcta no garantiza que el dato sea verdad: F6, `aplicaciones/pasarela/src/pasarela/validacion.py`.
