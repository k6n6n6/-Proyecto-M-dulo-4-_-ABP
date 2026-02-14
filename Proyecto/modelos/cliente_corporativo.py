"""
Gestor Inteligente de Clientes (GIC)
Proyecto Módulo 4 ABP
Autor: [Fabian Lucero]
Fecha: [10.02.2026]
Descripción: GIC es un sistema desarrollado en Python basado en Programación Orientada a Objetos y permite gestionar distintos tipos de clientes
"""
from modelos.cliente import Cliente


class ClienteCorporativo(Cliente):
    def __init__(self, id, nombre, email, activo=True, empresa="EmpresaDesconocida"):
        super().__init__(id, nombre, email, activo)
        self._empresa = empresa

    @property
    def empresa(self):
        return self._empresa

    @empresa.setter
    def empresa(self, valor):
        if not valor:
            raise ValueError("La empresa no puede estar vacía")
        self._empresa = valor

    def to_dict(self):
        data = super().to_dict()
        data["empresa"] = self.empresa
        return data
