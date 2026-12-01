# Curso: Fundamentos de Programación (213022)
# Fase 5 - Evaluación Final POA
# Problema 3: Gestión de reabastecimiento de inventario
def calcular_cantidad_pedido(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo según su stock.
    """
    if stock_actual < stock_minimo:
        cantidad_a_pedir = stock_minimo - stock_actual
    else:
        cantidad_a_pedir = 0
    return cantidad_a_pedir
def generar_reporte_reabastecimiento(matriz_inventario):
    """
    Recorre la matriz de inventario y muestra el nombre del artículo
    junto con la cantidad exacta que debe ser solicitada.
    """
    print("=" * 55)
    print(f"{'ARTÍCULO':<30} | {'CANTIDAD A PEDIR':>20}")
    print("=" * 55)

    for articulo in matriz_inventario:
        # Extracción de columnas según formato:
        # [0: Código, 1: Nombre, 2: Stock actual, 3: Stock mínimo requerido]
        codigo = articulo[0]
        nombre = articulo[1]
        stock_actual = articulo[2]
        stock_minimo = articulo[3]
        cantidad_pedir = calcular_cantidad_pedido(stock_actual, stock_minimo)
        print(f"{nombre:<30} | {cantidad_pedir:>20}")
    print("=" * 55)
def main():
    # Matriz con al menos 5 artículos:
    # [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
    inventario = [
        ["ART-001", "Teclado Mecánico USB", 12, 20],
        ["ART-002", "Mouse Óptico Inalámbrico", 35, 30],
        ["ART-003", "Monitor LED 24 Pulgadas", 8, 15],
        ["ART-004", "Cable HDMI 2.0 (2m)", 50, 50],
        ["ART-005", "Disco SSD 512GB NVMe", 4, 10],
        ["ART-006", "Memoria RAM DDR4 16GB", 18, 12],
    ]
    print("\nREPORTE DE REABASTECIMIENTO DE INVENTARIO\n")
    generar_reporte_reabastecimiento(inventario)
if __name__ == "__main__":
    main()