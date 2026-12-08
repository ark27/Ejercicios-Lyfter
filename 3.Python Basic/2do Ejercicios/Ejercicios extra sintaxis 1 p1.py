print ("---Precio final de producto---")
price = float(input("Ingrese el precio $ del producto: "))
if price < 100:
    discount = price * 0.02
    val = "2%"
else:
    discount = price *0.10
    val = "10%"
final_price = price - discount
print (f"Se le aplica un descuento de: {val}")
print (f"El precio final de producto es: {final_price}$")