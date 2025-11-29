
#..........................................................................

#Bitwise operator

a=7   #0111
b=5   #0101
ans=a&b
print(ans) #5

res=a|b
print(res) #7

r=a^b
print(r) #2

#..........................................................................


#Swapping of 2 nos using bitwise opertor

a=2
b=5
print("Befor swapping is: a=",a,"b=",b) #a=2 b=5
a=a^b
b=a^b
a=a^b
print("After swapping is: a=",a,"b=",b) #a=5 b=2

#..........................................................................
