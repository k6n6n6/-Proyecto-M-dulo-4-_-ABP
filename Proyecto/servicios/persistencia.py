"""
Gestor Inteligente de Clientes (GIC)
Proyecto Módulo 4 ABP
Autor: [Fabian Lucero]
Fecha: [10.02.2026]
Descripción: GIC es un sistema desarrollado en Python basado en Programación Orientada a Objetos y permite gestionar distintos tipos de clientes
"""
import json
import os


RUTA = "data/clientes.json"


def guardar_clientes(clientes):
    os.makedirs(os.path.dirname(RUTA), exist_ok=True)

    with open(RUTA, "w", encoding="utf-8") as f:
        json.dump(
            [c.to_dict() for c in clientes],
            f,
            indent=4,
            ensure_ascii=False
        )


def cargar_clientes():
    if not os.path.exists(RUTA):
        return []

    with open(RUTA, "r", encoding="utf-8") as f:
        return json.load(f)
