from abc import ABC, abstractmethod

class Shape(ABC):
    
    @abstractmethod
    def calculate_perimeter(self):
        pass

    @abstractmethod
    def calculate_area(self):
        pass

class Circle(Shape):
    def __init__(self,radius):
        if radius <= 0:
            raise ValueError ("radius must be a positive number")        
        self.radius = radius

    def calculate_perimeter(self):
        perimeter = 3.14159 * self.radius * 2
        return perimeter

    def calculate_area(self):
        area = 3.14159 * (self.radius**2)
        return area


class Square(Shape):
    def __init__(self,side):
        if side <= 0:
            raise ValueError ("side must be a positive number")
                
        self.side = side

    def calculate_perimeter(self):
        perimeter = self.side * 4
        return perimeter

    def calculate_area(self):
        area = self.side**2
        return area


class Rectangle(Shape):
    def __init__(self, width, height):
        if width <= 0 or height <= 0 :
            raise ValueError ("Width and height must be positive numbers")
        
        self.width = width
        self.height = height

    def calculate_area(self):
        area = self.width * self.height
        return area
    
    def calculate_perimeter(self):
        perimeter = self.width*2 + self.height*2
        return perimeter


def main():
    try:
        radius = float(input("for circle enter radius: "))
        side = float(input("for square enter side: "))
        height = float(input("for Rectangle enter height: "))
        width = float(input("for Rectangle enter width: "))

        my_circle = Circle(radius)
        my_square = Square(side)
        my_rectangle = Rectangle(width, height)

    except ValueError as error:
        print(f"Error: {error}")

    else:
        print(f"Circle - Perimeter: {my_circle.calculate_perimeter():.2f}")
        print(f"Circle - Area: {my_circle.calculate_area():.2f}")
        print()    
        print(f"Square - Perimeter: {my_square.calculate_perimeter():.2f}")
        print(f"Square - Area: {my_square.calculate_area():.2f}")
        print()           
        print(f"Rectangle - Perimeter: {my_rectangle.calculate_perimeter():.2f}")
        print(f"Rectangle - Area: {my_rectangle.calculate_area():.2f}")
        print()   


if __name__ == "__main__":
    main()
