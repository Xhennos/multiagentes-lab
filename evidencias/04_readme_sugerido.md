# Gestor de Tareas con Prioridad (`multiagentes_lab`)

Aplicación modular en Python estándar que gestiona tareas en memoria con niveles de prioridad validados (`alta`, `media`, `baja`), desarrollada mediante un flujo controlado de roles separados (Planificador, Implementador, Revisor y Documentador) con lectura de requisitos por **MCP** y verificación continua en **GitHub Actions**.

## Funciones principales (`tareas.py`)

- `agregar(tareas, titulo, prioridad="media")`: registra una tarea validando título no vacío y prioridad permitida (`ValueError` ante entradas inválidas).
- `pendientes(tareas)`: retorna el listado actual de tareas registradas.
- `filtrar_por_prioridad(tareas, prioridad)`: devuelve únicamente las tareas que coinciden con la prioridad indicada.

## Ejecución de pruebas y flujo multiagente

```bash
python -m unittest discover -s tests -v
python multiagentes.py --modo proponer
python multiagentes.py --modo revisar
python multiagentes.py --modo documentar
```
