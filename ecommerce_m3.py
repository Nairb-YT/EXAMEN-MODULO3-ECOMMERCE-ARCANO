"""
PROGRAMA PRINCIPAL
"""
from catalogo import obtener_catalogo, listar_productos, buscar_productos
from carrito import agregar_al_carrito, mostrar_carrito_y_total, vaciar_carrito
from menu import mostrar_menu


def main() -> None:
    catalogo = obtener_catalogo()
    carrito = []
    opcion = ""

    while opcion != "0":
        mostrar_menu()
        opcion = input("Selecciona una opcion: ")
        if opcion == "1":
            listar_productos(catalogo)

        elif opcion == "2":
            texto = input("Ingrese nombre o categoria: ")
            resultados = buscar_productos(catalogo, texto)

            if len(resultados) == 0:
                print("No se encontraron objetos")
            else:
                for id_producto in resultados:
                    producto = catalogo[id_producto]
                    print(
                        f"{id_producto} - {producto['nombre']} | "
                        f"{producto['categoria']} | "
                        f"{producto['precio']} PA"
                    )

        elif opcion == "3":
            agregar_al_carrito(catalogo, carrito)

        elif opcion == "4":
            mostrar_carrito_y_total(carrito)

        elif opcion == "5":
            vaciar_carrito(carrito)

        elif opcion == "0":
            print("Saliste del Mercado Arcano")

        else:
            print("Opcion invalida")


if __name__ == "__main__":
    main()