import math


class cse:
    def mech(self, radius):
        return math.pi * (radius ** 2)


r = float(input("Enter the radius of the circle: "))
obj = cse()
print("Area of the circle:", obj.mech(r))
