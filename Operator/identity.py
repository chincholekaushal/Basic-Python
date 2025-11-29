#..........................................................................

#Identity Opertors


x=["Apple","Banana"]
y=["Apple","Banana"]
z=x
print(id(x)) #2102832226496
print(id(z)) #2102832226496

print(x is z) #true
print(x is not z) #false

print(id(x)) #2102832226496
print(id(y)) #2102832374528

print(x is y) #false
print(x is not y) #true

print(x==y) #true

#..........................................................................
