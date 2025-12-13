#1. captuturar datos
def capturar_datos():
    cantidad_productos=int(input("¿cuantos productos va a ingresar?"))
    return cantidad_productos

#2. analizar datos
def analizar_datos(cantidad_productos):
    subtotal=0
    lista_compras="" 

    for i in range(1,cantidad_productos+1):
        print("producto",i)

        precio=float(input("ingrese el precio unitario:"))
        cantidad=int(input("ingrese la cantidad:"))

        total_producto=precio*cantidad
        subtotal=subtotal+total_producto

        lista_compras=lista_compras+"producto"+str(i)+"$"+str(total_producto)+"\n"

    if subtotal>1000:
        descuento=subtotal*0.10
        mensaje_descuento="se aplico un 10% de descuneto."
    elif subtotal>500:
        descuento=subtotal*0.05
        mensaje_descuento="se aplicou un 5% de descuento."
    else:
        descuento=0
        mensaje_descuento="no se aplico descuento."

    total_pagar=subtotal-descuento
    return subtotal,descuento,total_pagar,mensaje_descuento,lista_compras

#3. mostrar ressultados
def mostrar_resultados(subtotal,descuento, total_pagar,mensaje_descuento,lista_compras):
    print("resultados")
    print("detalle de producto:")
    print(lista_compras)
    print("subtotal:",subtotal)
    print("descuento:",descuento)
    print("total a pagar:",total_pagar)
    print("mensaje:",mensaje_descuento)

#********programa principal********
cantidad_productos=capturar_datos()
subtotal,descuento,total_pagar,mensaje_descuento,lista_compras=analizar_datos(cantidad_productos)
mostrar_resultados(subtotal,descuento,total_pagar,mensaje_descuento,lista_compras)
       