"""
Módulo catálogo
Catálogo de productos de hechicería medieval
Moneda utilizada: PA (Peso Arcano)
"""

from typing import Dict, List


def obtener_catalogo() -> Dict[int, dict]:
    """
    Crea y retorna el catálogo inicial de productos mágicos
    """
    catalogo = {
        # POCIONES
        1: {"nombre": "Pocion de Curacion menor", "categoria": "pociones", "precio": 8500},
        2: {"nombre": "Pocion de Mana azul", "categoria": "pociones", "precio": 10500},
        3: {"nombre": "Pocion de Fuerza temporal", "categoria": "pociones", "precio": 15000},

        # HECHIZOS
        4: {"nombre": "Pergamino de Bola de fuego", "categoria": "hechizos", "precio": 22000},
        5: {"nombre": "Hechizo de Invisibilidad breve", "categoria": "hechizos", "precio": 30000},
        6: {"nombre": "Encantamiento de Proteccion arcana", "categoria": "hechizos", "precio": 27000},

        # ARMAS MÁGICAS
        7: {"nombre": "Espada Runica del Norte", "categoria": "armas_magicas", "precio": 95000},
        8: {"nombre": "Arco Elfico encantado", "categoria": "armas_magicas", "precio": 78000},
        9: {"nombre": "Daga Sombría", "categoria": "armas_magicas", "precio": 62000},

        # RELIQUIAS
        10: {"nombre": "Amuleto del Antiguo mago", "categoria": "reliquias", "precio": 48000},
        11: {"nombre": "Anillo de Sellado espiritual", "categoria": "reliquias", "precio": 52000},
        12: {"nombre": "Libro Prohibido del Cónclave", "categoria": "reliquias", "precio": 88000},
    }

    return catalogo


def listar_productos(catalogo: Dict[int, dict]) -> None:
    """
    Productos del catálogo
    """
    print("\nCATALOGO DE HECHICERIA")
    for id_producto, datos in catalogo.items():
        print(
            f"{id_producto} - {datos['nombre']} | "
            f"{datos['categoria']} | "
            f"{datos['precio']} PA"
        )


def buscar_productos(catalogo: Dict[int, dict], texto: str) -> List[int]:
    """
    Busca productos por nombre o categoria
    Retorna una lista de ids que encuentra
    """
    encontrados = []

    for id_producto, datos in catalogo.items():
        if texto.lower() in datos["nombre"].lower() or texto.lower() in datos["categoria"].lower():
            encontrados.append(id_producto)

    return encontrados