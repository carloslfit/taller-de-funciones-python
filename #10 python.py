#1. capturar datos

def capturar_horas():
    horas = int(input("Digite las horas extra del empleado (negativo para finalizar): "))
    return horas

#2. analizar datos
def calcular_bonificaciones():
    total_bonificacion = 0        
    empleados_bonificados = 0     

    while True:
        horas = capturar_horas()

        if horas < 0:
            break

        if horas > 5:
            bonificacion = horas * 15
        else:
            bonificacion = horas * 10

        total_bonificacion += bonificacion
        empleados_bonificados += 1

        print(f"Bonificación del empleado: ${bonificacion}")

    return total_bonificacion, empleados_bonificados

#3. mostrar resultados

def mostrar_resultados(total, empleados):
    print("\nresultados de bonificaciones")
    print(f"Empleados bonificados: {empleados}")
    print(f"Total pagado en bonificaciones: ${total}")

#********programa principal********

total, empleados = calcular_bonificaciones()
mostrar_resultados(total, empleados)


