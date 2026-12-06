CATEGORIA_OBJETIVO = "Postres"
UMBRAL_PRECIO = 10000
PORCENTAJE_DESCUENTO = 15


def calcular_precio_final(categoria, precio_base):
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        valor_descuento = precio_base * PORCENTAJE_DESCUENTO / 100
        return precio_base - valor_descuento

    return precio_base


def main():
    # Cada fila contiene el nombre, la categoría y el precio base en pesos.
    menu = [
        ["Torta de chocolate", "Postres", 15000],
        ["Brownie", "Postres", 10000],
        ["Helado", "Postres", 8000],
        ["Limonada", "Bebidas", 6000],
        ["Hamburguesa", "Platos fuertes", 24000],
        ["Empanadas", "Entradas", 12000],
    ]

    print("PROMOCIÓN DEL MENÚ")
    print(
        f"Descuento del {PORCENTAJE_DESCUENTO} % en la categoría "
        f"{CATEGORIA_OBJETIVO} para precios superiores a ${UMBRAL_PRECIO} COP."
    )
    print()

    for nombre, categoria, precio_base in menu:
        precio_final = calcular_precio_final(categoria, precio_base)
        print(f"{nombre} | Base: ${precio_base:.2f} | Final: ${precio_final:.2f}")


if __name__ == "__main__":
    main()
