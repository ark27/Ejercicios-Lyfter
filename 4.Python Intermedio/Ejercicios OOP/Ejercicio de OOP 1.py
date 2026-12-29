class Circle:
    def __init__(self,radius):
        self.radius = radius

    def get_area(self):
        area = 3.14159 * (self.radius**2)
        return area

my_circle = Circle(4)   

my_area = my_circle.get_area()

print(f"El area de mi circulo es {my_area} cm2")