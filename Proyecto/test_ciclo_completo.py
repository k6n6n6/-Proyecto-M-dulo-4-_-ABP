"""
Gestor Inteligente de Clientes (GIC)
Proyecto Módulo 4 ABP
Autor: [Fabian Lucero] ft [ChatGPT]
Fecha: [14.02.2026]
Descripción: GIC es un sistema desarrollado en Python basado en Programación Orientada a Objetos y permite gestionar distintos tipos de clientes

*ESTE ARCHIVO LO CREE CON AYUDA DE CHATGPT PARA HACER PRUEBAS DE
 CICLO COMPLETO DE CLIENTES, INCLUYENDO AGREGAR, EDITAR, ELIMINAR Y VERIFICAR PERSISTENCIA.
 TAMBIEN INCLUYE PRUEBAS DE VALIDACIONES Y ERRORES.
"""

import unittest
import os
from servicios.gestor_clientes import GestorClientes
from modelos.cliente_regular import ClienteRegular
from modelos.cliente_premium import ClientePremium
from modelos.cliente_corporativo import ClienteCorporativo
from utils.excepciones import EmailInvalidoError, ClienteDuplicadoError
from servicios.persistencia import RUTA

class TestCicloCompletoAvanzado(unittest.TestCase):

    def setUp(self):
        # Limpiar JSON antes de cada prueba
        if os.path.exists(RUTA):
            os.remove(RUTA)
        self.gestor = GestorClientes()

    def test_ciclo_cliente(self):
        # Agregar clientes
        c1 = ClienteRegular(101, "Juanito", "juanito@knn.com", puntos=10)
        c2 = ClientePremium(102, "Pepita", "pepita@knn.com", descuento=0.2)
        c3 = ClienteCorporativo(103, "KNN Corp", "contacto@knn.com", empresa="KNN Corp")
        self.gestor.agregar_cliente(c1)
        self.gestor.agregar_cliente(c2)
        self.gestor.agregar_cliente(c3)

        self.assertEqual(len(self.gestor.listar_clientes()), 3)

        # Editar cliente
        self.gestor.editar_cliente(101, nuevo_nombre="Juanito Bug", nuevo_email="juanito.bug@knn.com")
        cliente_editado = next(c for c in self.gestor.listar_clientes() if c.id == 101)
        self.assertEqual(cliente_editado.nombre, "Juanito Bug")
        self.assertEqual(cliente_editado.email, "juanito.bug@knn.com")

        # Eliminar cliente
        self.gestor.eliminar_cliente(102)
        ids_restantes = [c.id for c in self.gestor.listar_clientes()]
        self.assertNotIn(102, ids_restantes)

        # Reiniciar gestor y verificar persistencia
        nuevo_gestor = GestorClientes()
        ids_cargados = [c.id for c in nuevo_gestor.listar_clientes()]
        self.assertIn(101, ids_cargados)
        self.assertIn(103, ids_cargados)
        self.assertNotIn(102, ids_cargados)

    def test_errores_y_validaciones(self):
        # Cliente con email inválido
        with self.assertRaises(EmailInvalidoError):
            ClienteRegular(200, "Ana", "correo_invalido")

        # Cliente duplicado
        c1 = ClienteRegular(201, "Pepe", "pepe@knn.com")
        self.gestor.agregar_cliente(c1)
        with self.assertRaises(ClienteDuplicadoError):
            self.gestor.agregar_cliente(c1)

        # Editar cliente inexistente
        with self.assertRaises(ValueError):
            self.gestor.editar_cliente(999, nuevo_nombre="NoExiste")

if __name__ == "__main__":
    unittest.main()
