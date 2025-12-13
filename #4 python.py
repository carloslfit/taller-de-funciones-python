#capturar datos 
def capturar_datos():
    total=int(input("ingrese la cantidad de unidades del lote:"))
    return total
#analizar datos
def analizar_datos(total_unidades):
    contador=1

    defectuosas=0
    registro_fallas=""
    registro_ok=""

    while contador <=total_unidades:
        print("\nunidad",contador)
        estado =input("ingrese d si es defectuoso o O si esta ok:")

        if estado=="d" or estado=="D":
            defectuosas=defectuosas+1
            registro_fallas=registro_fallas+"fallo en unidad"+str(contador)+"\n"
        else:
            registro_ok=registro_ok+"unidad"+str(contador)+"ok\n"
        
        contador=contador+1

        porcentaje=(defectuosas/total)*100

        return defectuosas,porcentaje,registro_fallas,registro_ok
 
 #mostrar resultados   
def mostrar_resultados(total,defectuosas, porcentaje,registro_fallas,registr_ok):
    print("resultados del lote")
    print("total de unidades:",total)
    print("defectuosas",defectuosas)
    print("porcentaje",porcentaje)
    
    print("registro de fallas")
    print(registro_fallas)

    print("registro de unidades ok")
    print(registro_ok)

#programa principal
total=capturar_datos()
defectuosas,pocentaje,registro_fallas,registro_ok=analizar_datos(total)
mostrar_resultados(total,defectuosas,pocentaje,registro_fallas,registro_ok)