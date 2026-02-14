"""
Gestor Inteligente de Clientes (GIC)
Proyecto Módulo 4 ABP
Autor: [Fabian Lucero]
Fecha: [10.02.2026]
Descripción: GIC es un sistema desarrollado en Python basado en Programación Orientada a Objetos y permite gestionar distintos tipos de clientes
"""
import logging
from utils.excepciones import ClienteDuplicadoError
from servicios.persistencia import guardar_clientes, cargar_clientes
from modelos.cliente_regular import ClienteRegular
from modelos.cliente_premium import ClientePremium
from modelos.cliente_corporativo import ClienteCorporativo


class GestorClientes:
    def __init__(self):
        self.clientes = []
        self._cargar()

    def agregar_cliente(self, cliente):
        if any(c.id == cliente.id for c in self.clientes):
            raise ClienteDuplicadoError("Cliente duplicado")

        self.clientes.append(cliente)
        guardar_clientes(self.clientes)
        logging.info(f"CLIENTE_AGREGADO | id={cliente.id} | email={cliente.email}")
    
    def editar_cliente(self, id_cliente, nuevo_nombre=None, nuevo_email=None):
        for cliente in self.clientes:
            if cliente.id == id_cliente:

                if nuevo_nombre is not None:
                    cliente.nombre = nuevo_nombre

                if nuevo_email is not None:
                    cliente.email = nuevo_email

                guardar_clientes(self.clientes)
                logging.info(f"CLIENTE_EDITADO | id={id_cliente}")
                return

        logging.warning(f"Intento de editar cliente inexistente | id={id_cliente}")
        raise ValueError("Cliente no encontrado")
    
    def eliminar_cliente(self, id):
        self.clientes = [c for c in self.clientes if c.id != id]
        guardar_clientes(self.clientes)
        logging.info(f"Cliente {id} eliminado correctamente")

    def listar_clientes(self):
        return self.clientes
    
    def _cargar(self):
        data = cargar_clientes()

        for item in data:
            try:
                tipo = item.get("tipo")

                if tipo == "ClienteRegular":
                    cliente = ClienteRegular(
                        item["id"],
                        item["nombre"],
                        item["email"],
                        item.get("activo", True),
                        item.get("puntos", 0)
                    )

                elif tipo == "ClientePremium":
                    cliente = ClientePremium(
                        item["id"],
                        item["nombre"],
                        item["email"],
                        item.get("activo", True),
                        item.get("descuento", 0.0)
                    )

                elif tipo == "ClienteCorporativo":
                    cliente = ClienteCorporativo(
                        item["id"],
                        item["nombre"],
                        item["email"],
                        item.get("activo", True),
                        item.get("empresa", "EmpresaDesconocida")
                    )

                else:
                    logging.error(f"Tipo de cliente desconocido: {tipo}")
                    continue

                self.clientes.append(cliente)

            except KeyError as e:
                logging.error(f"Error cargando cliente. Campo faltante: {e}")
            except Exception as e:
                logging.error(f"Error inesperado al cargar cliente: {e}")
