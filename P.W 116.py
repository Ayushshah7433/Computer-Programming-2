def pi():
    a=int(input("enter the principal:"))
    b=int(input("enter the rate:"))
    c=int(input("enter the time:"))
    d=(a*b*c)/100
    print("(",a,"*",b,"*",c,")","/",100,"=",d)
    print("the interest is:",d)

pi()
