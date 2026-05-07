n = int(input("Número de obreros: "))

for i in range(n):
    print("Obrero", i+1)
    
    horas = float(input("Horas trabajadas: "))
    
    if horas <= 40:
        salario = horas * 20
    else:
        extras = horas - 40
        salario = (40 * 20) + (extras * 25)
    
    print("Salario semanal:", salario)