class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

class Inventory:
    def __init__(self):
        self.inventory = []

    def add_product(self, product):
        self.inventory.append(product)

    def show_products(self):
        for product in self.inventory:
            print(product.name)
            print(product.price)
            print(product.quantity)
            print()

    def total_value(self):
        total = 0
        for product in self.inventory:
            total += (product.price * product.quantity) 
        return total

def main():
    product1 = Product("Coca-Cola",1000,5)
    product2 = Product("Fanta",900,5)
    product3 = Product("Pepsi",950,7)
    product4 = Product("Big Cola",800,2)

    sodas = Inventory()

    sodas.add_product(product1)
    sodas.add_product(product2)
    sodas.add_product(product3)
    sodas.add_product(product4)
    
    sodas.show_products()
    print(f"El valor total del inventario es {sodas.total_value()}")

if __name__ == "__main__":
    main()