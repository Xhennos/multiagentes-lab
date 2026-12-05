# Propuesta de Implementación — Agente Implementador

## Archivo `tareas.py`
```python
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
```

## Archivo `tests/test_tareas.py`
```python
import unittest
from tareas import agregar, filtrar_por_prioridad, pendientes


class TestTareas(unittest.TestCase):
    def test_agregar(self):
        tareas = []
        creada = agregar(tareas, "Leer")
        self.assertEqual(creada["id"], 1)
        self.assertEqual(creada["prioridad"], "media")

    def test_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar([], " ")

    def test_prioridad_por_defecto_y_pendientes(self):
        tareas = []
        agregar(tareas, "Preparar entrega")
        self.assertEqual(len(pendientes(tareas)), 1)
        self.assertEqual(pendientes(tareas)[0]["prioridad"], "media")

    def test_prioridad_invalida_no_muta_lista(self):
        tareas = []
        with self.assertRaises(ValueError):
            agregar(tareas, " Desplegar ", "critica")
        self.assertEqual(tareas, [])

    def test_filtrar_por_prioridad_valida_e_invalida(self):
        tareas = []
        agregar(tareas, "Corregir fallo", "alta")
        agregar(tareas, "Actualizar guía", "baja")
        agregar(tareas, "Revisar PR", "alta")
        altas = filtrar_por_prioridad(tareas, "alta")
        self.assertEqual([t["titulo"] for t in altas], ["Corregir fallo", "Revisar PR"])
        with self.assertRaises(ValueError):
            filtrar_por_prioridad(tareas, "ninguna")


if __name__ == "__main__":
    unittest.main()
```
