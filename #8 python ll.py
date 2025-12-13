#1. capturar datos
def capturar_edad():
    return int(input("Digite la edad del participante (0 para finalizar): "))


#2. analizar datos
def analizar_encuesta():
    suma_edades = 0         
    total_participantes = 0       
    publico_objetivo = 0          
    registro_texto = ""           

    while True:
        edad = capturar_edad()

        if edad == 0:
            break

        total_participantes += 1
        suma_edades += edad
        registro_texto += f"Edad registrada: {edad}\n"

        if edad >= 25 and edad <= 45:
            publico_objetivo += 1

    if total_participantes > 0:
        promedio = suma_edades / total_participantes
    else:
        promedio = 0

    return publico_objetivo, promedio, registro_texto, total_participantes



#3. mostrar resultados
def mostrar_resultados(publico, promedio, registro, total):
    print("\nresultado de la encuesta")
    print(f"Total de participantes: {total}")
    print(f"Público objetivo (25 a 45 años): {publico}")
    print(f"Edad promedio: {promedio:.2f}")
    print("\nRegistro de edades:")
    print(registro)




publico, promedio, registro, total = analizar_encuesta()
mostrar_resultados(publico, promedio, registro, total)

