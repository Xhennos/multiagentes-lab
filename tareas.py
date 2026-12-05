"""Gestor en memoria de tareas con validación estricta de prioridad."""

PRIORIDADES_VALIDAS = ("alta", "media", "baja")


def _validar_prioridad(prioridad: str) -> str:
    if not isinstance(prioridad, str):
        raise ValueError("Prioridad inválida: debe ser texto")
    valor = prioridad.strip().lower()
    if valor not in PRIORIDADES_VALIDAS:
        raise ValueError(f"Prioridad inválida: {prioridad!r}. Use alta, media o baja.")
    return valor


def agregar(tareas: list[dict], titulo: str, prioridad: str = "media") -> dict:
    if not isinstance(titulo, str):
        raise ValueError("Título obligatorio")
    titulo_limpio = titulo.strip()
    if not titulo_limpio:
        raise ValueError("Título obligatorio")
    prio_limpia = _validar_prioridad(prioridad)
    tarea = {
        "id": len(tareas) + 1,
        "titulo": titulo_limpio,
        "prioridad": prio_limpia,
    }
    tareas.append(tarea)
    return tarea


def pendientes(tareas: list[dict]) -> list[dict]:
    return list(tareas)


def filtrar_por_prioridad(tareas: list[dict], prioridad: str) -> list[dict]:
    prio_limpia = _validar_prioridad(prioridad)
    return [t for t in tareas if t.get("prioridad") == prio_limpia]
