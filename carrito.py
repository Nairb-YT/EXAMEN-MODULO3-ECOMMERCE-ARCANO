"""
Módulo carrito
Maneja el saco de viaje del aventurero
"""

from typing import Dict, List


def agregar_al_carrito(catalogo: Dict[int, dict], carrito: List[dict]) -> None:
    """
    Agrega un producto al carrito validando id y cantidad
    """
    try:
        id_producto = int(input("Ingrese id del Producto: "))
        cantidad = int(input("Ingrese Cantidad: "))

        if cantidad <= 0:
            print("La Cantidad debe ser Mayor a 0")
            return

        if id_producto not in catalogo:
            print("El producto no Existe")
            return

        producto = catalogo[id_producto]

        carrito.append({
            "id": id_producto,
            "nombre": producto["nombre"],
            "precio": producto["precio"],
            "cantidad": cantidad
        })

        print("Objeto añadido al saco de viaje")

    except ValueError:
        print("Debe ingresar numeros validos")


def mostrar_carrito_y_total(carrito: List[dict]) -> float:
    """
    Muestra el carrito y retorna el total a pagar
    """
    if len(carrito) == 0:
        print("El saco de viaje esta vacio")
        return 0.0

    total = 0.0
    print("\nSACO DE VIAJE DEL AVENTURERO")

    for item in carrito:
        subtotal = item["precio"] * item["cantidad"]
        total += subtotal
        print(
            f"{item['id']} - {item['nombre']} | "
            f"Cantidad: {item['cantidad']} | "
            f"Precio: {item['precio']} PA | "
            f"Subtotal: {subtotal} PA"
        )

    print(f"TOTAL A PAGAR: {total} PA")
    return total


def vaciar_carrito(carrito: List[dict]) -> None:
    """
    Vacia el carrito
    """
    carrito.clear()
    print("El saco de viaje ha sido vaciado")