import math

def pc():
    a = int(input("Enter center a: "))
    b = int(input("Enter center b: "))
    r = int(input("Enter radius: "))
    
    c = int(input("Enter point c: "))
    d = int(input("Enter point d: "))
    
    e = math.sqrt(math.pow(c - a, 2) + math.pow(d - b, 2))
    
    if e < r:
        print("Point lies inside the circle")
    elif e == r:
        print("Point lies on the circle")
    else:
        print("Point lies outside the circle")

pc()
