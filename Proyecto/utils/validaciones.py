"""
Gestor Inteligente de Clientes (GIC)
Proyecto Módulo 4 ABP
Autor: [Fabian Lucero]
Fecha: [10.02.2026]
Descripción: GIC es un sistema desarrollado en Python basado en Programación Orientada a Objetos y permite gestionar distintos tipos de clientes
"""
import re


def validar_email(email):
    patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(patron, email) is not None
