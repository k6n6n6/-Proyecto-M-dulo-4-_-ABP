"""
Gestor Inteligente de Clientes (GIC)
Proyecto Módulo 4 ABP
Autor: [Fabian Lucero]
Fecha: [10.02.2026]
Descripción: GIC es un sistema desarrollado en Python basado en Programación Orientada a Objetos y permite gestionar distintos tipos de clientes
"""
from utils.validaciones import validar_email
from utils.excepciones import EmailInvalidoError


class Cliente:
    def __init__(self, id, nombre, email, activo=True):
        self.id = id
        self._nombre = nombre
        self._email = email
        self._activo = activo
        self._validar()

    @property
    def nombre(self):
        return self._nombre

    @nombre.setter
    def nombre(self, nuevo_nombre):
        if not nuevo_nombre:
            raise ValueError("El nombre no puede estar vacío")
        self._nombre = nuevo_nombre

    @property
    def email(self):
        return self._email

    @email.setter
    def email(self, nuevo_email):
        if not validar_email(nuevo_email):
            raise EmailInvalidoError("Email inválido")
        self._email = nuevo_email

    @property
    def activo(self):
        return self._activo

    @activo.setter
    def activo(self, valor):
        if not isinstance(valor, bool):
            raise ValueError("Activo debe ser True o False")
        self._activo = valor


    def _validar(self):
        if len(self.nombre) < 3:
            raise ValueError("El nombre debe tener al menos 3 caracteres")

        if not validar_email(self.email):
            raise EmailInvalidoError("Email inválido")
        

    def to_dict(self):
        return {
            "id": self.id,
            "nombre": self.nombre,
            "email": self.email,
            "activo": self.activo,
            "tipo": self.__class__.__name__
        }

    def __str__(self):
        return f"[{self.id}] {self.nombre} - {self.email}"
    
    def __eq__(self, other):
        if not isinstance(other, Cliente):
            return False
        return self.id == other.id

    def __hash__(self):
        return hash(self.id)
