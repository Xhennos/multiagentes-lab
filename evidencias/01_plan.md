# Plan Técnico de Implementación — Gestión de Prioridades

## 1. Requisito Autorizado Obtenido vía MCP (`requisito_prioridad`)
- Agregar soporte de prioridades `alta`, `media` o `baja` en las tareas registradas, usando `media` como valor por defecto.
- Rechazar cualquier otro valor de prioridad lanzando `ValueError` sin mutar la lista de tareas.
- Implementar la función `filtrar_por_prioridad(tareas, prioridad)`.
- Conservar intacta la compatibilidad con `agregar(tareas, titulo)` y `pendientes(tareas)`.
- Incorporar pruebas unitarias para casos válidos, inválidos y de regresión.

## 2. Contrato de Funciones Propuesto (`tareas.py`)
1. `agregar(tareas, titulo, prioridad="media")`:
   - Recorta espacios extremos en `titulo`; si queda vacío lanza `ValueError("Título obligatorio")`.
   - Normaliza `prioridad` si es cadena (`strip().lower()`) y valida pertenencia estricta a `{"alta", "media", "baja"}`; en caso contrario lanza `ValueError("Prioridad inválida")` antes de modificar `tareas`.
   - Construye `{"id": len(tareas) + 1, "titulo": titulo, "prioridad": prioridad}`, lo inserta y lo retorna.
2. `pendientes(tareas)`:
   - Mantiene su firma y retorna copia superficial `list(tareas)`.
3. `filtrar_por_prioridad(tareas, prioridad)`:
   - Valida que la prioridad solicitada pertenezca a `{"alta", "media", "baja"}` (lanza `ValueError` si no es válida).
   - Retorna una nueva lista con las tareas cuyo campo `"prioridad"` coincide exactamente.

## 3. Criterios de Aceptación y Plan de Pruebas (`tests/test_tareas.py`)
- **AC-01 (Regresión base):** `agregar(tareas, "Leer")` sigue funcionando con 2 argumentos y asigna `id == 1` y `prioridad == "media"`.
- **AC-02 (Regresión validación título):** `agregar([], " ")` sigue lanzando `ValueError`.
- **AC-03 (Prioridad explícita válida):** se aceptan `"alta"`, `"media"` y `"baja"`.
- **AC-04 (Rechazo de prioridad inválida):** `agregar(tareas, "X", "urgente")` lanza `ValueError` y deja `tareas` intacta.
- **AC-05 (Filtrado por prioridad):** `filtrar_por_prioridad(tareas, "alta")` devuelve únicamente los elementos de prioridad alta y rechaza filtros inválidos con `ValueError`.
