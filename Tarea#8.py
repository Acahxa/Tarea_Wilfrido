#Leer 10 números e imprimir solamente los números positivos Inicio
num=0
for i in range (10):
    num = float(input("Ingresa un numero: "))
    
    #Separar los numeros positivos de los negativos
    num=num<0

print("NUM",num)