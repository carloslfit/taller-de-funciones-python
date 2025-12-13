#1. capturar datos
def capturar_datos():
    cantidad=int(input("¿cuantos empleados va a ingresar?"))
    return cantidad

#2.analizar datos
def analizar_datos(cantidad):
    contador=1
    total_nomina=0
    detalle=""

    while contador<=cantidad:
        print("empleado",contador)

        horas=float(input("horas trabajadas:"))
        valor=float(input("valor por hora:"))

        salario=horas*valor
        total_nomina=total_nomina+salario

        detalle=detalle+"empleado"+str(contador)+":$"+str(salario)+""
        contador=contador+1
        return total_nomina,detalle
    
#3. mostrar resultado
def mostrar_resutados(total_nomina,detalle):
    print("resultados")
    print("detalle salarios:")
    print(detalle)
    print("total nomina:",total_nomina)

#********programa principal********

cantidad=capturar_datos()
total_nomina,detalle=analizar_datos(cantidad)
mostrar_resutados(total_nomina,detalle)

    
   