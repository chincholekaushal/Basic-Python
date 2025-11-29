#.........................................................................

def hello():
    print("Hello wrold")

def good():
    print("Good Afternoon")

def bye():
    hello()
    print("Byeeee...")    

good()
hello() #calling of function
bye()

#...........................................................................

#1) Addition of two numbers by using function

def add():
    a=20
    b=10
    c=a+b
    print("Addition= ",c)

def sub():
    a=20
    b=10
    c=a-b
    print("Substraction=",c)

def mul():
    a=20
    b=10
    c=a*b    
    print("Mulatilpication=",c)

def div():
    a=20
    b=10
    c=a/b    
    print("Division=",c)  


add()
sub()
mul()
div() 

#.......................................................................................

#2) Area of rectangle

def rect():
    l=2
    b=4
    area=l*b
    print("Area of reactangle=",area)

rect()

#........................................................................................

#3) Area of circle

def circle():
    r=2
    area=3.14*r*r
    print("Area of circle=",area)

circle()

#...........................................................................................