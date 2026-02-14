"""
Gestor Inteligente de Clientes (GIC)
Proyecto Módulo 4 ABP
Autor: [Fabian Lucero]
Fecha: [10.02.2026]
Descripción: GIC es un sistema desarrollado en Python basado en Programación Orientada a Objetos y permite gestionar distintos tipos de clientes
"""
import unittest
from servicios.gestor_clientes import GestorClientes
from modelos.cliente_regular import ClienteRegular
from utils.excepciones import ClienteDuplicadoError

class TestGestorClientes(unittest.TestCase):

    def setUp(self):
        # Creamos un gestor limpio antes de cada prueba
        self.gestor = GestorClientes()
        self.gestor.clientes = []  # Reinicia lista de clientes

    def test_agregar_cliente(self):
        cliente = ClienteRegular(1, "Juan", "juan@knn.com")
        self.gestor.agregar_cliente(cliente)
        self.assertIn(cliente, self.gestor.clientes)

    def test_agregar_cliente_duplicado(self):
        cliente = ClienteRegular(1, "Juan", "juan@knn.com")
        self.gestor.agregar_cliente(cliente)
        with self.assertRaises(ClienteDuplicadoError):
            self.gestor.agregar_cliente(cliente)

    def test_eliminar_cliente(self):
        cliente = ClienteRegular(2, "Ana", "ana@knn.com")
        self.gestor.agregar_cliente(cliente)
        self.gestor.eliminar_cliente(2)
        self.assertNotIn(cliente, self.gestor.clientes)

    def test_listar_clientes(self):
        cliente1 = ClienteRegular(3, "Luis", "luis@knn.com")
        cliente2 = ClienteRegular(4, "Maria", "maria@knn.com")
        self.gestor.agregar_cliente(cliente1)
        self.gestor.agregar_cliente(cliente2)
        lista = self.gestor.listar_clientes()
        self.assertEqual(len(lista), 2)
        self.assertIn(cliente1, lista)
        self.assertIn(cliente2, lista)
