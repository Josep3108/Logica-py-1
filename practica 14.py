print("Bienvenido a la tienda de JUMP-ADIDAS")
print("Como te llamas?")
nombre=input()
modelo=input("Cual modelo deseas? ")
talla=int(input("Que talla eres? -> "))
precio=100
descuento=precio*0.25
total=precio-descuento
print(f"""Cliente: {nombre}
Modelo: {modelo}
Talla: {talla}
Precio: {precio}
Descuento obtenido: {descuento}
Total: {total}""")