#....................................................................................

#2) Without return type with paramter

#....................................................................................

#1) Addition of two numbers by using function

def add(a,b):
    c=a+b
    print("Addition= ",c)
add(10,20)    

#.....................................................................................

#2) Area of rectangle

def react(l,b):
    area=l*b
    print("Area od reactangle= ",area)
react(2,4)

#......................................................................................

#3) Area of circle

def circle(r):
    area=3.14*r*r
    print("Area of circle= ",area)
circle(2)

#.......................................................................................

#4) Factorial number

def fact(n):
    f=1
    for i in range(1,n+1):
     f=f*i
    print("Factorial= ",f) 

fact(4)

#..........................................................................................

#5) Grater number among 3 numbers

def greater(a,b,c):
    if a>b and a>c:
       print("a is a greater ")
    elif b>a and b>c:
       print("b is a greater ")   
    else:
       print("c is a greater ")
    
greater(10,45,89)     


#............................................................................................

    