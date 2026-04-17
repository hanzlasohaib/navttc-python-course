class Shape:
    def area(self):
        print("This is the area of a shape")


class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        print("Area of Circle:", 3.14 * self.radius * self.radius)


class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        print("Area of Rectangle:", self.length * self.width)


class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        print("Area of Triangle:", 0.5 * self.base * self.height)


shapes = [
    Circle(5), 
    Rectangle(4, 6), 
    Triangle(3, 8)
    ]


for s in shapes:
    s.area()

















import math

class Shape:
    def area(self):
        return 0  

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def area(self):
        return math.pi * self.radius * self.radius

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

class Triangle(Shape):
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def area(self):
        return 0.5 * self.base * self.height


shapes = [
    Circle(5),
    Rectangle(4, 6),
    Triangle(3, 8)
]


for shape in shapes:
    print("Area of", type(shape).__name__, "is", round(shape.area(), 2))

