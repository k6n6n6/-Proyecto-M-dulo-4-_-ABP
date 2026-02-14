"""
Gestor Inteligente de Clientes (GIC)
Proyecto Módulo 4 ABP
Autor: [Fabian Lucero]
Fecha: [10.02.2026]
Descripción: GIC es un sistema desarrollado en Python basado en Programación Orientada a Objetos y permite gestionar distintos tipos de clientes
"""

from servicios.gestor_clientes import GestorClientes
from modelos.cliente_regular import ClienteRegular
from modelos.cliente_premium import ClientePremium
from modelos.cliente_corporativo import ClienteCorporativo
from servicios.logger_config import configurar_logger


def mostrar_menu():
    print("""
SISTEMA DE CLIENTES:
1. Agregar cliente
2. Listar clientes
3. Editar cliente
4. Eliminar cliente
5. Salir
            """)


def crear_cliente():
    print("""
SELECCIONE TIPO DE CLIENTE:
1. Regular
2. Premium
3. Corporativo
          """)

    tipo = input("Seleccione una opción: ")

    try:
        id_cliente = int(input("ID: "))
        nombre = input("Nombre: ")
        email = input("Email: ")

        if tipo == "1":
            puntos = int(input("Puntos iniciales: "))
            return ClienteRegular(id_cliente, nombre, email, puntos)

        elif tipo == "2":
            descuento = float(input("Descuento (ej: 0.1): "))
            return ClientePremium(id_cliente, nombre, email, descuento)

        elif tipo == "3":
            empresa = input("Empresa: ")
            return ClienteCorporativo(id_cliente, nombre, email, empresa)

        else:
            print("Tipo inválido.")
            return None

    except ValueError:
        print("Error: datos inválidos.")
        return None


def main():
    configurar_logger()
    gestor = GestorClientes()

    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            cliente = crear_cliente()
            if cliente:
                gestor.agregar_cliente(cliente)
                print("Cliente agregado correctamente.")

        elif opcion == "2":
            clientes = gestor.listar_clientes()
            for cliente in clientes:
                print(cliente)

        elif opcion == "3":
            try:
                id_editar = int(input("ID del cliente a editar: "))
                nuevo_nombre = input("Nuevo nombre: ")
                nuevo_email = input("Nuevo email: ")

                gestor.editar_cliente(
                    id_editar,
                    nuevo_nombre if nuevo_nombre else None,
                    nuevo_email if nuevo_email else None
                )

                print("Cliente actualizado con exito.")

            except ValueError as e:
                print(e)

        elif opcion == "4":
            try:
                id_eliminar = int(input("ID del cliente a eliminar: "))
                gestor.eliminar_cliente(id_eliminar)
                print("Cliente eliminado.")
            except ValueError:
                print("ID inválido.")

        elif opcion == "5":
            print("Saliendo del sistema...")
            break

        else:
            print("Opción inválida.")


if __name__ == "__main__":
    main()
