class Rectangle:
    def __init__(self, width, height):
        if width < 0 or height < 0 :
            raise ValueError ("Width and height must be positive numbers")
        
        self.width = width
        self.height = height

    def get_area(self):
        area = self.width * self.height
        return area

    def get_perimeter(self):
        perimeter = self.width*2 + self.height*2
        return perimeter

def main():
    try:
        height = float(input("Enter height: "))
        width = float(input("Enter width: "))

        rectangle = Rectangle(width, height)

    except ValueError as error:
        print(f"Error: {error}")

    else:
        print(f"Area: {rectangle.get_area()}")
        print(f"Perimeter: {rectangle.get_perimeter()}")


if __name__ == "__main__":
    main()