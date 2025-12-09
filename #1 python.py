# 1. capturar datos
def capturar_datos():
    calificacion=float(input("ingrese la calificacion del pedido (1 al 5) o 0 para terminer:"))
    return calificacion

# 2. analizar catos
def procesara(acum,cont_excelentes,calificacion):
    acum=acum+calificacion
    
    if calificacion==5:
        cont_exceletes=cont_exceletes + 1
        return acum,cont_exceletes
    
def operacion(acum,total_pedidos,cont_excelentes):
    if total_pedidos>0:
        promedio=acum/total_pedidos
        
    else: promedio=0
    
    print("total de pedidos procesados:",total_pedidos)
    print("puntuacion total acumuladas:",acum)
    print("pedidos excelentes(5 estrellas):",cont_excelentes)
    
# programa principal
total_pedidos=int(input("cuantos pedidos va a calificar como maximo:"))

acum=0
cont_excelentes=0
cont_real=0

for i in range(total_pedidos):
    calificacion=capturar_datos()
    
    if calificacion==0:
        break
 
cont_real+=1
acun,cont_excelentes= procesara(acum,cont_excelentes,calificacion)
operacion(acum,cont_real,cont_excelentes)

    
        