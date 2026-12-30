import datetime
import json


productos_input = {
    1: "Telefono",
    2: "Tablet",
    3: "Laptop"
}


productos_precio = {
    "Telefono": 1000,
    "Tablet": 1500,
    "Laptop": 2000
}


def registrar_pedido_python(numero):
    producto = productos_input[numero]
    precio = productos_precio[producto]
    fecha = datetime.datetime.now().isoformat()
    registro = {"Producto": producto, "Precio": precio, "Fecha": fecha}

    try:
        with open("Pedidos.json", "r") as file:
            pedidos = json.load(file)
    except FileNotFoundError:
        pedidos = []

    pedidos.append(registro)

    with open("Pedidos.json", "w") as file:
        json.dump(pedidos, file, indent=4)

    print("Pedido realizado con normalidad")


def mostrar_pedidos():
    with open("Pedidos.json", "r") as file:
        pedidos_total = json.load(file)

    total = 0

    for pedido in pedidos_total:
        producto = pedido["Producto"]
        precio = pedido["Precio"]
        print(f"{producto} - ${precio}")
        total += precio

    print(f"Total vendido: ${total}")


while True:
    print("\n1. Registrar pedido\n2. Ver pedidos\n3. Salir")
    opcion = input("Elige una opcion: ")

    if opcion == "1":
        while True:
            try:
                print("Productos\n1.- Telefono\n2.- Tablet\n3.- Laptop")
                numero = int(input("Que producto desea? (Escriba un numero del 1 al 3, por favor): "))
                if numero not in productos_input:
                    print("Numero no valido")
                else:
                    break
            except ValueError:
                print("Usa unicamente numeros del 1 al 3")
        registrar_pedido_python(numero)
    elif opcion == "2":
        mostrar_pedidos()
    elif opcion == "3":
        break
    else:
        print("Opcion no valida")