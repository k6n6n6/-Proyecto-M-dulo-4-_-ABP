"""
Gestor Inteligente de Clientes (GIC)
Proyecto Módulo 4 ABP
Autor: [Fabian Lucero]
Fecha: [10.02.2026]
Descripción: GIC es un sistema desarrollado en Python basado en Programación Orientada a Objetos y permite gestionar distintos tipos de clientes
"""
from modelos.cliente import Cliente


class ClientePremium(Cliente):
    def __init__(self, id, nombre, email, activo=True, descuento=0.1):
        super().__init__(id, nombre, email, activo)
        self._descuento = descuento

    @property
    def descuento(self):
        return self._descuento

    @descuento.setter
    def descuento(self, valor):
        if not 0 <= valor <= 1:
            raise ValueError("El descuento debe estar entre 0 y 1")
        self._descuento = valor

    def to_dict(self):
        data = super().to_dict()
        data["descuento"] = self.descuento
        return data
