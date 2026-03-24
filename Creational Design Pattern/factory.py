from abc import ABC, abstractmethod


#abstract class
class Shape(ABC):
    @abstractmethod
    def draw(self):
        pass
#concrete class
class Circle(Shape):
    def draw(self):
        return "Drawing Circle"
#concrete class
class Square(Shape):
    def draw(self):
        return "Drawing Square"
#this is factory class
class ShapeFactory:

    def create_shape(self, shape_type):
        if shape_type == "circle":
            return Circle()
        elif shape_type == "square":
            return Square()
        else:
            raise ValueError("Unknown shape type")


factory = ShapeFactory()                     # create factory object
shape = factory.create_shape("circle")       # create circle object
print(shape.draw())
