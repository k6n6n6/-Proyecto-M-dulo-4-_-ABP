"""
Gestor Inteligente de Clientes (GIC)
Proyecto Módulo 4 ABP
Autor: [Fabian Lucero]
Fecha: [10.02.2026]
Descripción: GIC es un sistema desarrollado en Python basado en Programación Orientada a Objetos y permite gestionar distintos tipos de clientes
"""
import unittest
from modelos.cliente import Cliente
from utils.excepciones import EmailInvalidoError


class TestCliente(unittest.TestCase):

    def test_creacion_cliente(self):
        cliente = Cliente(1, "Juan", "juan@email.com")
        self.assertEqual(cliente.nombre, "Juan")

    def test_email_invalido(self):
        with self.assertRaises(EmailInvalidoError):
            Cliente(2, "Ana", "correo_invalido")


if __name__ == "__main__":
    unittest.main()
