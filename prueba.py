import os, sys
import pandas as pd

ruta= r"C:\Users\Asus\Downloads\Dsetprueba.xlsx"

productos = pd.read_excel(ruta, sheet_name="productos")
pedidos = pd.read_excel(ruta, sheet_name="pedidos")
lineas = pd.read_excel(ruta, sheet_name="lineas_pedido")
facturas = pd.read_excel(ruta, sheet_name="facturas")


def total_pedido():
    
    df = lineas.merge(productos, on='producto_id')

    df["base"]=(
        df["precio_unitario"]*df["cantidad"]*(1-df["descuento"])
    )

    df["iva_valor"]=df["base"]*df["iva"]

    df["total"]=df["base"]+df["iva_valor"]

    resultado = df.groupby("pedido_id").agg(
        {"base":"sum",
        "iva_valor":"sum",
        "total":"sum"}
    )

    print(resultado.round(2))

def quiebre_stock():

    demanda = lineas.groupby("producto_id")["cantidad"].sum()

    stock = productos.set_index("producto_id")["stock_actual"]

    resultado = pd.concat([demanda, stock], axis=1)

    resultado["faltante"]=resultado["cantidad"]-resultado["stock_actual"]

    print(resultado[resultado["faltante"]>0].round(2))

def cartera_cliente():

    facturas["saldo"] = (
        facturas["monto"] - facturas["pagado"]
    )

    resultado = facturas[
        (facturas["estado"] == "publicada")
        & (facturas["saldo"] > 0)
    ]

    cartera = resultado.groupby("cliente")["saldo"].sum()

    print(cartera)

    print("\nTotal Cartera: ")
    print(cartera.sum().round(2)) 

def resumen_general():

    df = lineas.merge(productos, on='producto_id')
    df = df.merge(
        pedidos[["pedido_id", "cliente"]], 
        on = "pedido_id"
    )

    df["venta"] = (
        df["precio_unitario"] * df["cantidad"] * (1 - df["descuento"])
    )

    ventas_cliente = (
        df.groupby("cliente")["venta"].sum()
    )

    print("Total Vendido:")
    print(ventas_cliente.sum().round(2))

    print("\nVentas por Cliente:")
    print(ventas_cliente.round(2))

    print("\nMejor Cliente:")
    print(ventas_cliente.idxmax())  

while True:
    print("\nSeleccione una opción:")
    print("1. Total por Pedido")
    print("2. Quiebre de Stock")
    print("3. Cartera de Clientes")
    print("4. Resumen General")
    print("5. Salir")

    opcion = input("Ingrese el número de la opción: ")

    if opcion == "1":
        total_pedido()
    elif opcion == "2":
        quiebre_stock()
    elif opcion == "3":
        cartera_cliente()
    elif opcion == "4":
        resumen_general()
    elif opcion == "5":
        print("Saliendo del programa.")
        break
    else:
        print("Opción no válida, por favor intente nuevamente.")