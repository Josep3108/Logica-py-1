import random

print("Compra de Divisas")
Cantidad=random.randint(10,100)
tasa_bcv=148.25
tasa_binance=220.10
total_bcv=Cantidad*tasa_bcv
total_binance=Cantidad*tasa_binance
diferencia=total_binance-total_bcv
print("-"*30)
print(f"Para comprar {Cantidad} dolares ")
print("Si es a tasa BCV debes cancelar", round (total_bcv,2))
print("Si es a tasa Binance debes de cancelar", round(total_binance,2))
print("-"*30)
print("Diferencia: ",round (diferencia,2))
