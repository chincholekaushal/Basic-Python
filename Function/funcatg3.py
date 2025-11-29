#...........................................................................

#3) With return type without parameter.

#............................................................................

#1) Addtion of two number

def add():
    a=20
    b=10
    c=a+b
    return c

#res=add()
#print(res)
print(add())

#..............................................................................

#2) Area of reactangle

def react():
    l=2
    b=4
    area=l*b
    return area
print(react())

#..............................................................................

#3) Area of circle

def circle():
    r=2
    area=3.14*r*r
    return area    
print(circle())


#...............................................................................

#4) Factorial number

def fact():
   n=4
   f=1
   for i in range(1,n+1):
    f=f*i
   return f

print(fact())

#................................................................................

#5) graeter 3 no among  grater no

def greater():
    a=45
    b=69
    c=89
    if a>b and a>c:
       return a
    elif b>a and b>c:
      return b
    else:
       return c
    
print(greater())  

#...................................................................................
