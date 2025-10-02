import random
print("Bienvenido a Farmatodo")
print("Como te llamas?")
nombre=input()
print("Numero de Cedula")
cedula=int(input())
precio=random.randint(1,15)
producto=input("Cual producto vas a llevar?")
print(f"El producto sleccionado cuesta{precio}")
cantidad=int(input("Cuantos vas a llevar -> "))
subtotal=precio*cantidad
iva=subtotal*0.16
total=subtotal*iva
print(f"Cliente: {nombre}")
print(f"Producto: {producto} - Precio: {precio}$")
print(f"Total a pagar: {total}")