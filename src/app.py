# Sistema Web para la Gestión de Inventario de una Farmacia

def consultar_inventario():
    productos = [
        {"nombre": "Paracetamol", "stock": 50},
        {"nombre": "Ibuprofeno", "stock": 30}
    ]

    return productos


if __name__ == "__main__":
    inventario = consultar_inventario()

    print("Inventario disponible:")
    for producto in inventario:
        print(producto)
        # Versión 1.0 del sistema
# Módulo inicial de inventario configurado para control de versiones