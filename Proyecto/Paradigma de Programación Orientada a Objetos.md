# Proyecto: Gestor Inteligente de Clientes (GIC)
## Documento Explicativo – Paradigma de Programación Orientada a Objetos

---

## 1. Introducción

La Programación Orientada a Objetos (POO) es un paradigma de desarrollo de software que organiza el código en torno a objetos. Estos objetos representan entidades del mundo real y agrupan tanto los datos como los comportamientos relacionados.

Este enfoque permite desarrollar sistemas más estructurados, escalables y mantenibles, lo que resulta especialmente importante en aplicaciones empresariales como el Gestor Inteligente de Clientes (GIC).

---

## 2. Importancia de la POO en Sistemas Escalables

La POO facilita:

- **Modularidad:** El sistema se divide en clases organizadas.
- **Reutilización de código:** Mediante herencia.
- **Mantenimiento sencillo:** Cada clase cumple una responsabilidad específica.
- **Escalabilidad:** Permite agregar nuevos tipos de clientes sin modificar la estructura principal.
- **Seguridad:** Gracias al encapsulamiento de datos mediante atributos privados y propiedades.

En el contexto del proyecto GIC, esto permite gestionar distintos tipos de clientes de forma estructurada y preparada para futuras ampliaciones.

---

## 3. Aplicación de la POO en el Proyecto

### Clase Base: Cliente

**Atributos privados principales:**

- `id`
- `_nombre`
- `_email`
- `_activo`

**Métodos principales:**

- Validación interna de datos al crear o modificar objetos (`@property` y setters)
- Conversión a diccionario (`to_dict()`)
- Representación en texto (`__str__()`)
- Comparación entre objetos (`__eq__()`)
- Hashing de objetos (`__hash__()`)

### Subclases

- **ClienteRegular** – atributo privado: `_puntos`
- **ClientePremium** – atributo privado: `_descuento`
- **ClienteCorporativo** – atributo privado: `_empresa`

Cada subclase hereda de `Cliente` y mantiene la estructura base, agregando sus propios atributos privados específicos.

---

## 4. Principios de la POO Aplicados

### 4.1 Encapsulación

- Los datos del cliente se encuentran **protegidos** dentro de la clase mediante atributos privados.
- Las validaciones se ejecutan internamente al momento de crear o modificar el objeto, evitando inconsistencias.
- El acceso externo se realiza mediante `@property` y setters con validación.

### 4.2 Herencia

- Las clases `ClienteRegular`, `ClientePremium` y `ClienteCorporativo` heredan de `Cliente`.
- Evita duplicación de código y facilita mantenimiento.

### 4.3 Polimorfismo

- Todos los tipos de cliente derivan de la misma clase base.
- Cada tipo puede tener atributos o comportamientos específicos, pero pueden ser tratados como “Cliente” desde el sistema.

### 4.4 Abstracción

- El usuario interactúa con métodos como `agregar_cliente()` o `listar_clientes()` sin conocer la implementación interna.
- Oculta la complejidad del sistema, simplificando su uso.

---

## 5. Manejo de Excepciones y Validaciones

- Validación avanzada de email mediante expresiones regulares (`validar_email`).
- Excepciones personalizadas (`EmailInvalidoError`, `ClienteDuplicadoError`).
- Manejo estructurado de errores con bloques `try-except`.
- Registro de actividad mediante `logging`.

Esto garantiza **robustez y seguridad** en el sistema.

---

## 6. Persistencia de Datos

- La información de los clientes se almacena en archivos JSON (`clientes.json`).
- Permite **persistencia entre ejecuciones**.
- Estructura legible y estandarizada.
- Incluye todos los atributos privados de cada tipo de cliente (`_nombre`, `_email`, `_activo`, `_puntos`, `_descuento`, `_empresa`).

---

## 7. Conclusión

- El proyecto Gestor Inteligente de Clientes implementa correctamente los principios de POO.
- Aplica **encapsulación**, **herencia**, **polimorfismo** y **abstracción**.
- Gracias a esta estructura, el sistema es **modular**, **escalable** y **mantenible**, cumpliendo con los requerimientos establecidos y preparado para futuras mejoras.



### Resumen de Clases y Atributos

| Clase                | Atributos Privados                  | Métodos Públicos                                                                                |
|----------------------|-------------------------------------|-------------------------------------------------------------------------------------------------|
| Cliente              | `_nombre`, `_email`, `_activo`      | `nombre`, `email`, `activo`, `to_dict()`, `__str__()`, `__eq__()`                               |
| ClienteRegular       | `_puntos`                           | `__init__()`, `__str__()`                                                                       |
| ClientePremium       | `_descuento`                        | `__init__()`, `__str__()`                                                                       |
| ClienteCorporativo   | `_empresa`                          | `__init__()`, `__str__()`                                                                       |
| GestorClientes       | `clientes`                          | `agregar_cliente()`, `editar_cliente()`, `eliminar_cliente()`, `listar_clientes()`, `_cargar()` |
| EmailInvalidoError   | (hereda de Exception)               | -                                                                                               |
| ClienteDuplicadoError| (hereda de Exception)               | -                                                                                               |
