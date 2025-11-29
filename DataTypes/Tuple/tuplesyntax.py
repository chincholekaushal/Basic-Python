#..........................................................................................

#tuple---comm sep values within a ( )

# syntax=varname=(val1,val2,val3,...valn)

t=(10,20,30,40)
print(type(t))
print(t)

l=[10,20,30,40]
print(type(l))

s={10,20,30,40}
print(type(s))

n=230
print(type(n))

n="kiran"
print(type(n))

names="kaushal","sunny","ketan"
print(type(names))

#.........................................................................................

#2) () is not compulsary

t=12,34,"kaushal",34.6
print(type(t))

#.........................................................................................

#3) tuple with single value

t=(67,)
print(type(t))

#..........................................................................................

#4) immutable=not changeable----update/delete/insert is not possible

t=(10,20,30,40)
print(t)
print(t)
print(t)

#............................................................................................

#5) ordered---indexing/slicing is applicable

# 6) duplicate element is allwoed

#...........................................................................................

#7) less memory--speed fast

from sys import getsizeof
t=(10,20,30,40)
print(getsizeof(t))
print("Length of tuple=",len(t))

#...........................................................................................

#8) more memory---speed slow

l=[10,20,30,40]
print(getsizeof(l))

s={10,20,30,40}
print(getsizeof(s)) #more memory as compare to list and tuple

#............................................................................................

#9) support packing-----wrapping of multiple values into a single variable

a=10
b=20
c=30
x=a,b,c
print(x)

#................................................................................................

#10) unpacking---taking out values assign them to a different variables

t=(10,20,30)
a,b,c=t
print(a)
print(b)
print(c)

#...............................................................................................

#11) set---not support packing and unpacking

s=[10,20,30]
a,b,c=s
print(a)
print(b)
print(c)

#...............................................................................................

#list---
l=(10,20,30)
a,b,c=t
print(a)
print(b)
print(c)

#................................................................................................