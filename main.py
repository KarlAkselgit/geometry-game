from geometry import Point, Rectangle


def main():
    point = Point(3, 4)
    rectangle = Rectangle(Point(0, 0), Point(5, 6))
    print(point.distance(0, 0))
    print(point.falls_in_rectangle(rectangle.lowleft, rectangle.upright))
    print(rectangle.area())


if __name__ == "__main__":
    main()
