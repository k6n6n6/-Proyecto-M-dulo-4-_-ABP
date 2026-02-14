"""
Gestor Inteligente de Clientes (GIC)
Proyecto Módulo 4 ABP
Autor: [Fabian Lucero]
Fecha: [10.02.2026]
Descripción: GIC es un sistema desarrollado en Python basado en Programación Orientada a Objetos y permite gestionar distintos tipos de clientes
"""
from modelos.cliente import Cliente


class ClienteRegular(Cliente):
    def __init__(self, id, nombre, email, activo=True, puntos=0):
        super().__init__(id, nombre, email, activo)
        self._puntos = puntos

    @property
    def puntos(self):
        return self._puntos

    @puntos.setter
    def puntos(self, valor):
        if valor < 0:
            raise ValueError("Los puntos no pueden ser negativos")
        self._puntos = valor

    def to_dict(self):
        data = super().to_dict()
        data["puntos"] = self.puntos
        return data
