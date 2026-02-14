"""
Gestor Inteligente de Clientes (GIC)
Proyecto Módulo 4 ABP
Autor: [Fabian Lucero]
Fecha: [10.02.2026]
Descripción: GIC es un sistema desarrollado en Python basado en Programación Orientada a Objetos y permite gestionar distintos tipos de clientes
"""
import logging


def configurar_logger():
    logging.basicConfig(
        filename="data/logs.txt",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s"
    )
