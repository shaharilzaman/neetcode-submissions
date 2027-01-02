class CountSquares:

    def __init__(self):
        self.points = {}

    def add(self, point: List[int]) -> None:
        point = tuple(point)

        if point not in self.points:
            self.points[point] = 0

        self.points[point] += 1

    def count(self, point: List[int]) -> int:
        output = 0
        x = point[0]
        y = point[1]

        for px, py in self.points:

            if abs(px-x) == abs(py-y) and px != x:

                corner1 = (px,y)
                corner2 = (x,py)

                if corner1 in self.points and corner2 in self.points:

                    output += (
                        self.points[(px,py)]
                        * self.points[corner1]
                        * self.points[corner2]
                    )

        return output