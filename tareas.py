"""Gestor en memoria de tareas pendientes."""


def agregar(tareas: list[dict], titulo: str, prioridad: str = "media") -> dict:
    if not isinstance(titulo, str):
        raise ValueError("Título obligatorio")
    titulo_limpio = titulo.strip()
    if not titulo_limpio:
        raise ValueError("Título obligatorio")
    prio_limpia = prioridad.strip().lower()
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
    prio_limpia = prioridad.strip().lower()
    return [t for t in tareas if t.get("prioridad") == prio_limpia]
