"""Orquestador colaborativo con roles separados (Planificador, Implementador, Revisor y Documentador) + MCP."""

from __future__ import annotations

import argparse
import asyncio
import logging
import os
import subprocess
import sys
from pathlib import Path

from mcp import Client
from mcp.types import TextContent
from ollama import Client as OllamaClient

from mcp_requisitos import mcp

logging.getLogger("httpx").setLevel(logging.WARNING)

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

MODELO = os.environ.get("OLLAMA_MODEL", "qwen2.5-coder:3b")
OLLAMA_HOST = os.environ.get("OLLAMA_HOST", "http://127.0.0.1:11434")
EVID = Path("evidencias")
EVID.mkdir(exist_ok=True)


async def leer_requisito() -> str:
    async with Client(mcp) as cliente:
        resultado = await cliente.call_tool("requisito_prioridad", {})
        if resultado.is_error:
            raise RuntimeError("Falló la herramienta MCP")
        return "\n".join(x.text for x in resultado.content if isinstance(x, TextContent))


def consultar(rol: str, instruccion: str, datos: str) -> str:
    cliente_ollama = OllamaClient(host=OLLAMA_HOST)
    respuesta = cliente_ollama.chat(
        model=MODELO,
        messages=[
            {"role": "system", "content": f"[Rol: {rol}] {instruccion}"},
            {"role": "user", "content": datos},
        ],
    )
    return respuesta.message.content or ""


async def proponer() -> None:
    req = await leer_requisito()
    print(f"[MCP RequisitosLab -> requisito_prioridad]: {req}")
    base = Path("tareas.py").read_text(encoding="utf-8")

    plan = consultar(
        "planificador",
        "Eres planificador. Define pasos, criterios y pruebas. No escribas código ni inventes requisitos.",
        "REQUISITO MCP:\n" + req + "\nCÓDIGO:\n" + base,
    )
    (EVID / "01_plan.md").write_text(plan, encoding="utf-8")

    propuesta = consultar(
        "implementador",
        "Eres implementador. Propón tareas.py y tests completos. Conserva API antigua; no uses paquetes externos.",
        "REQUISITO:\n" + req + "\nPLAN:\n" + plan + "\nCÓDIGO ACTUAL:\n" + base,
    )
    (EVID / "02_propuesta.md").write_text(propuesta, encoding="utf-8")
    print("Trazas generadas correctamente: revise evidencias/01_plan.md y evidencias/02_propuesta.md.")


async def revisar() -> None:
    req = await leer_requisito()
    pruebas = subprocess.run(
        [sys.executable, "-m", "unittest", "discover", "-s", "tests", "-v"],
        capture_output=True,
        text=True,
        timeout=30,
    )
    evidencia = (
        "REQUISITO:\n"
        + req
        + "\nCÓDIGO:\n"
        + Path("tareas.py").read_text(encoding="utf-8")
        + "\nTESTS:\n"
        + Path("tests/test_tareas.py").read_text(encoding="utf-8")
        + "\nRESULTADO:\n"
        + pruebas.stdout
        + pruebas.stderr
    )
    informe = consultar(
        "revisor",
        "Eres revisor. Evalúa requisito, seguridad y pruebas. Señala faltantes; no afirmes que todo pasa si no hay evidencia.",
        evidencia,
    )
    (EVID / "03_revision.md").write_text(informe, encoding="utf-8")
    print("Exit code pruebas:", pruebas.returncode)
    print("Informe guardado: revise evidencias/03_revision.md.")


async def documentar() -> None:
    """Cuarto agente del reto de integración (Paso 32): propone README sin sobrescribir automáticamente."""
    plan = (EVID / "01_plan.md").read_text(encoding="utf-8") if (EVID / "01_plan.md").is_file() else ""
    codigo = Path("tareas.py").read_text(encoding="utf-8")
    sugerencia = consultar(
        "documentador",
        "Eres documentador técnico. Recibe el plan y el código aprobado y sugiere un README claro sin modificar archivos de código.",
        "PLAN APROBADO:\n" + plan + "\nCÓDIGO APROBADO:\n" + codigo,
    )
    (EVID / "04_readme_sugerido.md").write_text(sugerencia, encoding="utf-8")
    print("Propuesta documental guardada en evidencias/04_readme_sugerido.md.")


def main() -> None:
    ap = argparse.ArgumentParser(description="Orquestador multiagente con MCP")
    ap.add_argument("--modo", choices=["proponer", "revisar", "documentar"], help="Modo de ejecución")
    args = ap.parse_args()
    modo = args.modo or input("Modo (proponer/revisar/documentar): ").strip().lower()
    if modo == "revisar":
        asyncio.run(revisar())
    elif modo == "documentar":
        asyncio.run(documentar())
    else:
        asyncio.run(proponer())


if __name__ == "__main__":
    main()
