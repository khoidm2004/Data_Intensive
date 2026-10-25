from functools import reduce

myList: list[int] = [2, 3, 5, 7, 11, 13, 17, 19, 21, 23, 29, 31, 37, 41, 43]

cubeSum: int = reduce(lambda x, y: x+y, map(lambda x: x**3, myList))

smallestFuncValue: int = reduce(lambda x, y: min(x,y), map(lambda x: x**2-34*x+325, myList))