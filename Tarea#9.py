#Una compañía de seguros tiene contratados a n vendedores. Cada uno hace tres ventas a la semana. 
#Su política de pagos es que un vendedor recibe un sueldo base, y un 10% extra por comisiones de sus ventas. 
#El gerente de su compañía desea saber cuánto dinero obtendrá en la semana cada vendedor por concepto de comisiones por las tres ventas realizadas, y cuanto tomando en cuenta su sueldo base y sus comisiones.



n = int(input("Número de vendedores: "))

contador = 0

while contador < n:
    sueldo = float(input("Sueldo base: "))
    
    while sueldo >= 0:   # solo para usar while + break
        total_ventas = float(input("Total de las 3 ventas: "))
        break
    
    comision = total_ventas * 0.10
    total = sueldo + comision
    
    print("Comisión:", comision)
    print("Total a pagar:", total)
    
    contador = contador + 1