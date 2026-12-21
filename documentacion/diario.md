# Diario del TFG · Lacrum

Una entrada por día, al terminar el bloque de trabajo. Formato fijo:
horas · hecho · problemas · decisiones · siguiente. Presupuesto: unas 3 h al día.

## Vie 18 dic 2026 · F0
- Horas: 3 h
- Hecho: estructura del monorepo, con pre-commit y la CI en verde. Claves de
  API creadas con límite de gasto y .env.example en el repositorio.
- Problemas: ninguno.
- Decisiones: ninguna.
- Siguiente: modelo local y herramientas de la memoria.

## Sáb 19 dic 2026 · F0
- Horas: 3 h
- Hecho: Ollama instalado con qwen3:8b. Overleaf y Zotero preparados para la
  memoria, y tablero del proyecto creado.
- Modelo local: qwen3:8b (5,2 GB en disco). Cargado ocupa unos 6 GB de memoria
  y corre en la GPU; una respuesta corta tarda unos 2-3 s.
- Problemas: ninguno.
- Decisiones: ninguna.
- Siguiente: planificación y entrega al tutor.

## Dom 20 dic 2026 · F0 · H0
- Horas: 3 h
- Hecho: Gantt y tabla de riesgos terminados, diario empezado, plan de trabajo
  enviado al tutor y apartado de metodología escrito en la memoria. Etiqueta
  v0.0.1.
- Problemas: ninguno.
- Decisiones: ninguna.
- Siguiente: empezar F1, los prototipos de aprendizaje (lun 21 dic).

## 21 dic
- **Horas:** 3h
- **Hecho:** plantilla de prototipos y LiteLLM con el alias `base`; P1 de salida estructurada (10/10).
- **Problemas:** la master key de LiteLLM rota en el YAML; `uv add` lanzado desde la raíz; `uv init --app` creaba un paquete (hace falta `--no-package`); Pylance en modo estricto sobre los prototipos.
- **Siguiente paso:** P1b, comparar el modelo remoto con `qwen3:8b`.
