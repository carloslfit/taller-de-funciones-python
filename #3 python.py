def capturar_datos():
    tipo=input("tipo(d=deposito,r=retiro,fin para salir):")
    monto=0
    if tipo !="fin":
        monto=int(input("ingrese el monto:"))
    return tipo,monto
def analizar_datos(tipo,monto,saldo,cont,texto):
    if tipo=="deposito":
        saldo+=1
        texto+="deposito realizado"
    elif tipo=="retiro":
        if saldo-monto>=0:
            saldo-=monto
            cont+=1
            texto+="retiro realizado"
        else:
            texto+="retiro realizado"
    return saldo,cont,texto
def mostrar_resultado(saldo,cont,texto):
    print("saldo final:",saldo)
    print("transacciones:",cont)
    print(texto)

saldo=1000
contador=0
acumulador_texto=""

while True:
    tipo,monto=capturar_datos()
    if tipo=="fin":
        break
    saldo,contador,acumulador_texto=analizar_datos(tipo,monto,saldo,contador,acumulador_texto)
    mostrar_resultado(saldo,contador,acumulador_texto)