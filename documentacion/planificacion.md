# Planificación del TFG · Lacrum

## Fechas fijas y ritmo

- Inicio: jueves 17 de diciembre de 2026.
- Fin del núcleo y el panel avanzado: domingo 2 de mayo de 2027.
- Inicio del cierre: lunes 3 de mayo de 2027.
- Borrador de la memoria al tutor: domingo 9 de mayo de 2027.
- Depósito: domingo 30 de mayo de 2027.
- Exposición: entre el 7 y el 11 de junio de 2027 (el día que fije la universidad).

Ritmo: unas 3 horas diarias, todos los días. Son 137 días (unas 411 h) hasta el 2 de mayo
y 28 días (unas 84 h) de cierre hasta el depósito.

## Plan de trabajo

| Tarea | Entregable | Inicio | Fin |
|---|---|---|---|
| T1 Planificación y formación en agentes de IA | Plan de trabajo y prototipos de aprendizaje | 17 dic | 6 ene |
| T2 Estudio del estado del arte | Informe comparativo de soluciones y trabajos relacionados | 7 ene | 14 ene |
| T3 Análisis de requisitos y diseño del experimento | Especificación de requisitos e hipótesis prerregistradas | 15 ene | 20 ene |
| T4 Diseño de la arquitectura | Documento de arquitectura y decisiones (ADR) | 21 ene | 28 ene |
| T5 Preparación del entorno de validación | Empresa de pruebas con sus procesos | 29 ene | 6 feb |
| T6 Desarrollo del núcleo de Lacrum | Pasarela, ejecución durable y aprobaciones | 7 feb | 12 mar |
| T7 Estrategias de agentes, aplicación y panel | Seis estrategias, aplicación del cliente y panel | 13 mar | 26 abr |
| T8 Validación experimental | Benchmark TxBench, resultados y análisis | 5 abr | 21 abr |
| T9 Redacción de la memoria | Borrador de la memoria el 9 de mayo y versión final | 20 dic | 29 may |
| T10 Publicación y preparación de la defensa | Versión 1.0 publicada y presentación | 10 may | 11 jun |

La T7 se interrumpe del 5 al 21 de abril, mientras se hace la T8, y retoma el panel
del 22 al 26. La T9 abarca casi todo el proyecto porque la memoria se escribe a
trozos, a medida que avanza el trabajo.

```mermaid
gantt
    title Lacrum · plan de trabajo (17 dic 2026 – 11 jun 2027)
    dateFormat YYYY-MM-DD
    axisFormat %d/%m
    tickInterval 2week
    T1 Planificación y formación        :t1, 2026-12-17, 21d
    T2 Estado del arte                  :t2, 2027-01-07, 8d
    T3 Requisitos y diseño experimental :t3, 2027-01-15, 6d
    T4 Diseño de la arquitectura        :t4, 2027-01-21, 8d
    T5 Entorno de validación            :t5, 2027-01-29, 9d
    T6 Núcleo de Lacrum                 :t6, 2027-02-07, 34d
    T7 Estrategias, aplicación y panel  :t7, 2027-03-13, 45d
    T8 Validación experimental          :t8, 2027-04-05, 17d
    T9 Redacción de la memoria          :t9, 2026-12-20, 161d
    T10 Publicación y defensa           :t10, 2027-05-10, 33d
```

## Riesgos

| Riesgo | Probabilidad | Impacto | Mitigación |
|---|---|---|---|
| Ritmo insuficiente con 3 horas diarias | Media | Alto | No se recorta el plan base. Si una tarea se alarga, se usa el margen del cierre y se renuncia a las ampliaciones. Reviso el avance cada semana y, si el retraso se acumula, lo hablo pronto con el tutor. |
| Alcance que crece durante el desarrollo | Alta | Alto | Lo que no está en el plan base queda como ampliación o línea futura. Nada nuevo entra sin sacar otra cosa. |
| Demasiados servicios en local | Media | Medio | Perfiles de Docker Compose (`nucleo` y `novatrade`) para levantar solo lo necesario. |
| Sin acceso a NeoSoluciones | Media | Bajo | NovaTrade sobre Odoo ya es una validación sólida. La decisión se toma el 15 de enero. |
| Coste de las API de modelos | Media | Medio | Límite de gasto mensual por proveedor, modelos baratos para el volumen, modelos frontera solo en una parte de las pruebas y un modelo local con Ollama. |
| Curva de aprendizaje | Alta | Medio | Prototipos de aprendizaje antes de diseñar. |
| Tecnologías que cambian (MCP, LangGraph) | Alta | Medio | Versiones fijadas y una arquitectura de referencia que no depende de la tecnología. |
| Aparece un trabajo muy parecido | Media | Medio | Citarlo, compararse con él en TxBench y plantear la aportación como una mejora. |
| Resultados poco concluyentes | Media | Bajo | Un resultado negativo bien medido también es un resultado. |
| Que parezca un benchmark hecho a medida | Media | Alto | Al menos un 20 % de los escenarios de TxBench no los diseño yo: salen de benchmarks públicos, de ataques de inyección conocidos o de un compañero, y sus resultados se dan también por separado. Las hipótesis se registran antes de experimentar. |
| Comparar solo contra no tener control | Baja | Alto | Una tercera configuración, la pasarela convencional, con identidad, políticas por llamada y auditoría simple, pero sin nada transaccional. |
| Agotamiento | Media | Alto | Un máximo de 3 h al día, objetivos semanales pequeños y descanso de verdad tras cada entrega. |
| Días sin las 3 horas | Media | Medio | No recuperar alargando otro día. Lo anoto en el diario y lo decido en la revisión del domingo. |
| Tutor no disponible en fiestas | Alta | Bajo | Envíos por correo, agrupando varios si lo prefiere. |

## Reglas de seguimiento

- Cada domingo reviso el avance contra este plan.
- Si voy más de cinco días por detrás, uso el margen del cierre, renuncio a las
  ampliaciones y lo hablo con el tutor. Si voy por delante, ese tiempo queda como margen.
