'''
Write a python program to create a class called Shape with methods called 
getPerimeter() and getArea(). Create a subclass called Circle that overrides 
the getPerimeter() and getArea() methods to calculate the area and 
perimeter of a circle. 
'''

# Base class
class Shape:
    def getPerimeter(self):
        pass

    def getArea(self):
        pass


# Subclass Circle
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius

    def getPerimeter(self):
        return 2 * 3.14 * self.radius

    def getArea(self):
        return 3.14 * self.radius * self.radius


r = float(input("Enter radius of circle: "))
c = Circle(r)

print("Perimeter of Circle:", c.getPerimeter())
print("Area of Circle:", c.getArea())