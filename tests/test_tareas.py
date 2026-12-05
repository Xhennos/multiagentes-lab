"""Suite de pruebas de regresión, validación de prioridades y filtrado."""

import unittest
from tareas import agregar, filtrar_por_prioridad, pendientes


class TestTareas(unittest.TestCase):
    def test_agregar(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Leer")["id"], 1)

    def test_titulo_vacio(self):
        with self.assertRaises(ValueError):
            agregar([], " ")

    def test_prioridad_por_defecto_media(self):
        tareas = []
        creada = agregar(tareas, "Preparar laboratorio")
        self.assertEqual(creada["prioridad"], "media")
        self.assertEqual(len(pendientes(tareas)), 1)

    def test_prioridades_explicitas_validas(self):
        tareas = []
        self.assertEqual(agregar(tareas, "Incidente crítico", "alta")["prioridad"], "alta")
        self.assertEqual(agregar(tareas, "Consulta general", "baja")["prioridad"], "baja")

    def test_prioridad_invalida_lanza_error_sin_mutar(self):
        tareas = []
        with self.assertRaises(ValueError):
            agregar(tareas, "Desplegar", "urgente")
        self.assertEqual(tareas, [])

    def test_filtrar_por_prioridad(self):
        tareas = []
        agregar(tareas, "Corregir bug", "alta")
        agregar(tareas, "Leer guía", "baja")
        agregar(tareas, "Revisar PR", "alta")
        altas = filtrar_por_prioridad(tareas, "alta")
        self.assertEqual([t["titulo"] for t in altas], ["Corregir bug", "Revisar PR"])
        with self.assertRaises(ValueError):
            filtrar_por_prioridad(tareas, "inexistente")


if __name__ == "__main__":
    unittest.main()
