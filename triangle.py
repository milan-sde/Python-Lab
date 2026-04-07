import math
import sys

def areaTriangle(a, b, c):
    assert (a + b > c and a + c > b and b + c > a), "Invalid triangle: Triangle inequality not satisfied"

    s = (a + b + c) / 2
    return math.sqrt(s * (s - a) * (s - b) * (s - c))

def main():
    a = float(sys.argv[1])
    b = float(sys.argv[2])
    c = float(sys.argv[3])

    area = areaTriangle(a, b, c)
    print("Area of the triangle:", area)

if __name__ == "__main__":
    main()



