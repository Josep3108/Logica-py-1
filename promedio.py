print("Ingresa tus notas")
n1=float(input("Nota 1-> "))
n2=float(input("Nota 2-> "))
n3=float(input("Nota 3-> "))
promedio=(n1+n2+n3)/3
print(f"Tu promedio es {round(promedio,2)}")
if promedio>=10:
    print("APROBADO")
if promedio<=10:
    print("REPROBADO")
if promedio>=16:
    print("Buen trabajo, felicitaciones!")
if promedio<7:
    print("Esfuerzate mas!")            