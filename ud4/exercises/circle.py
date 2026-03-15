
from math import pi

class Circle:
    def __init__(self,radius,x=0,y=0):
        if radius < 0:
            raise ValueError("radius can't be less than 0")
        else:
            self.radius = radius

        self.x = x
        self.y = y

    def is_valid_radius(self,radius):
        return radius > 0

    def area(self):
        return round(pi*(self.radius**2),2)
    
    def circumference(self):
        return round(2*pi*self.radius,2)
    
    def set_radius(self,new_radius):
        if new_radius < 0:
            raise ValueError("radius can't be less than 0")
        else:
            self.radius = new_radius

    def contains(self,px,py):
        return ((self.x - px)**2) + ((self.y - py)**2) <= (self.radius**2)

    def __str__(self):
        return f"Circle(radius={self.radius}, center=({self.x},{self.y}))"

    

cercle1 = Circle(2,1,1)
cercle1.set_radius(5)

print(f"Área: {cercle1.area()}")
print(f"Circumferència: {cercle1.circumference()}")
print(f"Conté el punt (3,3): {cercle1.contains(3,3)}")
print(f"Conté el punt (7,7): {cercle1.contains(7,7)}")
print(cercle1)    


