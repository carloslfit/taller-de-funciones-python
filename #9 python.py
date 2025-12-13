#1. capturar datos
def capturar_venta():
    venta = int(input("Digite la cantidad vendida del día: "))
    return venta


#2. analizar datos
def controlar_inventario():
    stock = 50                    
    punto_reposicion = 10
    registro = ""                 
    dias = 0

    while True:
        venta = capturar_venta()
        dias += 1

        stock -= venta
        registro += f"Día {dias}: venta {venta}, stock actual {stock}\n"

        if stock <= punto_reposicion:
            registro += "Aviso de Reposición Urgente\n"
            break
    return stock, registro, dias

#3. mostrar resultados
def mostrar_resultados(stock, registro, dias):
    print("\nresultado de inventario")
    print(f"Días procesados: {dias}")
    print(f"Stock final: {stock}")
    print("\nRegistro de ventas:")
    print(registro)

#********programa principal********

stock, registro, dias = controlar_inventario()
mostrar_resultados(stock, registro, dias)

