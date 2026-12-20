products = [
    {"name": "Monitor", "category": "Electrónica", "price": 200},
    {"name": "Teclado", "category": "Electrónica", "price": 50},
    {"name": "Silla", "category": "Muebles", "price": 120},
    {"name": "Mesa", "category": "Muebles", "price": 180},
    {"name": "Mouse", "category": "Electrónica", "price": 25},
]

price_category = {}

for product in products:
    category = product.get("category","Unknown")
    if category not in price_category:
        price_category[category] = product.get("price")
    else:
        price_category[category] = price_category.get(category) + product.get("price")

print(price_category)
