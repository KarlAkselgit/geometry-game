from math import hypot


class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def falls_in_rectangle(self, lowleft, upright):
        """Check strict containment using corner Points or coordinate pairs."""
        if isinstance(lowleft, Point):
            lowleft = (lowleft.x, lowleft.y)
        if isinstance(upright, Point):
            upright = (upright.x, upright.y)

        left, bottom = lowleft
        right, top = upright
        return left < self.x < right and bottom < self.y < top

    def distance(self, x, y):
        return hypot(x - self.x, y - self.y)

    def distance_from_point(self, point):
        return self.distance(point.x, point.y)


class Rectangle:
    def __init__(self, lowleft_point, upright_point):
        self.lowleft = lowleft_point
        self.upright = upright_point

    def area(self):
        width = self.upright.x - self.lowleft.x
        height = self.upright.y - self.lowleft.y
        return width * height
