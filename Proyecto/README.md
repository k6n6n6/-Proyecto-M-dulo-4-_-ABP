# Gestor Inteligente de Clientes (GIC)

## Descripción
El Gestor Inteligente de Clientes (GIC) es un sistema desarrollado en Python basado en Programación Orientada a Objetos. Permite gestionar distintos tipos de clientes (ClienteRegular, ClientePremium, ClienteCorporativo), realizar validaciones avanzadas, mantener persistencia de datos en archivos JSON y registrar logs de operaciones realizadas.

---

## Ejecución del proyecto

1. El proyecto principal debe ejecutarse desde:

python main.py


2. Para testear un ciclo completo de operaciones (agregar → editar → eliminar → reiniciar → verificar carga), se puede usar:

python test_ciclo_completo.py


Nota: Para obtener resultados consistentes al ejecutar test_ciclo_completo.py, se recomienda vaciar o limpiar previamente el archivo "/data/clientes.json".
*este archivo (test_ciclo_completo.py) fue creado a modo de prueba y con ayuda de GPT, decidi agregarlo dentro de la entrega por temas de transparencia.

---

## Estructura principal

- modelos/ → Contiene las clases Cliente, ClienteRegular, ClientePremium, ClienteCorporativo.
- servicios/ → Funciones de persistencia en JSON.
- utils/ → Validaciones y excepciones personalizadas.
- gestor_clientes.py → Clase central para gestionar clientes.
- test_ciclo_completo.py → Test unitario de flujo completo.

---

## Características principales

- Creación, edición, eliminación y listado de clientes.
- Validaciones avanzadas de email.
- Encapsulamiento, herencia y polimorfismo.
- Persistencia de datos en archivos JSON.
- Registro de logs de operaciones.
- Pruebas unitarias para validar funcionalidades.
