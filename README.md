# Gestor de pedidos

Programa de terminal en Python para registrar pedidos y consultar el total vendido.

## Funciones

- Registrar un pedido (Telefono, Tablet o Laptop) con su precio y fecha.
- Guardar el historial en `Pedidos.json`.
- Ver los pedidos registrados y el total vendido.
- Validar las opciones que escribe la persona.

## Requisitos

Python 3. No necesita instalar bibliotecas externas.

## Uso

Desde la carpeta del proyecto:

```bash
python main.py
```

Elige una opción del menú:

```text
1. Registrar pedido
2. Ver pedidos
3. Salir
```

Ejemplo de la consulta de pedidos:

```text
Telefono - $1000
Laptop - $2000
Total vendido: $3000
```

## Limitaciones conocidas

- Se debe registrar al menos un pedido antes de consultar la lista.
- Si `Pedidos.json` está vacío o dañado, el programa se detiene con un error.
- `Pedidos.json` se guarda en la carpeta desde la que se ejecuta el programa.

## Aprendizaje

Proyecto para practicar diccionarios, funciones, validación de entradas y archivos JSON. Se desarrolló con orientación de una IA.
