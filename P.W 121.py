def ns():
    a=int(input("enter the gross salary:"))
    d=a+(a*0.1)-(a*0.03)
    print(a,"+","(",a,"*",0.1,")","-","(",a,"*",0.03,")","=",d)
    print("the net salary is:",d)

ns()
