"""Reproduce las cifras del informe a partir de los agregados publicados."""

import csv
from decimal import Decimal
from pathlib import Path


def leer(nombre):
    with Path(__file__).with_name(nombre).open(encoding="utf-8", newline="") as fuente:
        return list(csv.DictReader(fuente))


def porcentaje(parte, total):
    if not total:
        return "Sin base de cálculo"
    return f"{Decimal(parte) * 100 / total:.2f} %".replace(".", ",")


def main():
    ventas = leer("ventas.csv")
    bruto = sum(Decimal(fila["venta_bruta_eur"]) for fila in ventas)
    coste = sum(Decimal(fila["coste_producto_eur"]) for fila in ventas)
    descuento = sum(Decimal(fila["descuento_eur"]) for fila in ventas)
    print("Ventas brutas (EUR)", bruto)
    print("Coste de producto (EUR)", coste)
    print("Descuentos (EUR)", descuento)
    print("Margen sobre ventas brutas", porcentaje(bruto - coste, bruto))
    for fila in ventas:
        print(fila["categoria"], porcentaje(fila["venta_bruta_eur"], bruto))

    envios = leer("envios.csv")
    total = sum(int(fila["envios"]) for fila in envios)
    print("\nEnvíos", total)
    for fila in envios:
        print(fila["estado"], porcentaje(fila["envios"], total))


if __name__ == "__main__":
    main()
