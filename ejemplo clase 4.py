import random
print("Como te llamas?")
nombre=input()
print("Cual es tu salario?")
salario=input()
print("Cuanto vendiste este mes?")
montov=float (input())
print("Cuantas horas trabajaste?")
horast=int (input())
comision= montov*0.3
monto_horas=horast*5
deducciones=salario*0.05
salario_final=(salario+comision+monto_horas-deducciones)
print(f"""Empleado:{nombre}
Salario base{salario}
Comision por ventas: {comision}
Monto por horas trabajadas: {monto_horas}
IVSS: {deducciones}
Salario a Percibir:{salario_final}""")