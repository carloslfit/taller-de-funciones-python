#1. capturar datos 
def capturar_datos():
    cantidad=int(input("¿cuantos estudiantes vas a ingresar?"))
    return cantidad
 
def analizar_datos(cantidad):
    suma_notas=0
    detalle=""

    repetidor="x"*cantidad
    contador=1
    for i in repetidor:
        print("estudiante",contador)
        nota=float(input("ingrese la nota:"))

        suma_notas=suma_notas + nota
        detalle=detalle+ "estudiante"+str(contador)+":"+str(nota)+""
        contador=contador+1

    promedio=suma_notas/cantidad
    return promedio,detalle

def mostrar_resultaddos(promedio,detalle):
    print("resultados")
    print("listados de notas:")
    print(detalle)
    print("promedio final:",promedio)

cantidad=capturar_datos()
promedio,detalle=analizar_datos(cantidad)
mostrar_resultaddos(promedio,detalle)
