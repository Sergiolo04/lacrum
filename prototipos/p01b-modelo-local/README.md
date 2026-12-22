# P01b · Comparación con un modelo local

## Objetivo

Comparar la capacidad de un modelo remoto (GPT-4o-mini) y un modelo local
(Qwen3:8b) para generar salidas estructuradas, utilizando las mismas diez
frases, el mismo prompt y el mismo esquema de validación de Pydantic.

Evaluar las diferencias en validez estructural, corrección semántica y
tiempo medio de respuesta sin modificar la lógica del programa.

## Cómo ejecutarlo

Desde la carpeta `prototipos/p01b-modelo-local`, con las dependencias
instaladas mediante uv.

### Modelo remoto

Comprobar que el contenedor de LiteLLM está en ejecución:

```powershell
docker ps --filter name=f1-litellm
```

Ejecutar el prototipo:

```powershell
uv run --env-file ../.env.prototipos python main.py
```

### Modelo local

Con Ollama en ejecución, cargar previamente el modelo en memoria:

```powershell
ollama run qwen3:8b "hola"
```

Salir de la conversación con `/bye` y ejecutar:

```powershell
uv run --env-file ../.env.prototipos --env-file .env.ollama python main.py
```

El programa muestra la respuesta de cada petición y, al finalizar,
el número de respuestas estructuralmente válidas y el tiempo medio.

### Resultados

| Modelo | Válidas | Importes correctos | Tiempo medio |
|---|---:|---:|---:|
| GPT-4o-mini (base) | 10/10 | 8/8 | 1,29 s |
| Qwen3:8b | 7/10 | 1/8 | 12,61 s |

Para la frase con dos pedidos se considera correcto extraer el importe
del primero. Las respuestas truncadas se contabilizan como fallos.

## Qué he aprendido

- Es posible cambiar de proveedor y de modelo sin modificar el código
  Python, utilizando variables de entorno y APIs compatibles con el
  SDK de OpenAI.

- El modelo local fue aproximadamente 9,78 veces más lento que el
  remoto en las condiciones de este experimento.

- La validez estructural no garantiza la corrección semántica. Qwen3
  devolvió importes nulos en mensajes que sí especificaban una cantidad,
  mientras que GPT-4o-mini inventó el identificador de pedido 0 cuando
  este no aparecía en el mensaje.

- Tres respuestas de Qwen3 quedaron truncadas al alcanzar el límite
  de 1024 tokens, impidiendo obtener una salida estructurada válida.

- Para comparar modelos es importante mantener las mismas entradas,
  instrucciones y reglas de validación. Los resultados corresponden
  a una muestra reducida y a dos entornos de ejecución diferentes,
  por lo que no permiten establecer conclusiones generales.

- Qwen3:8b ocupó 6,2 GB de memoria y se ejecutó al 100 % en la GPU
  (medido con `ollama ps`).

- Con esta configuración, no usaría el modelo local para escrituras, y
  tampoco para lecturas que dependan de importes: solo acertó 1 de 8. En
  los demás devolvió `null` o se cortó antes de terminar. Antes de
  descartarlo habría que probar a ajustar el esquema o el prompt.

## Qué usaré en Lacrum

- F6: validación estructural y comprobación de precondiciones antes de
  ejecutar operaciones mediante la pasarela de gobierno.
  `aplicaciones/pasarela/src/pasarela/validacion.py`.

- F9: desacoplamiento de los agentes respecto al proveedor mediante
  los alias de modelos de `config/litellm.yaml`, incorporando la
  configuración del modelo local.

- F11: construcción de TxBench para automatizar la recogida de métricas
  y la comparación de configuraciones.

- F12: evaluación experimental de modelos locales y remotos,
  considerando su precisión, latencia y adecuación a las operaciones
  empresariales.
