#............................................................

#Addition of 2 nos

a=int(input("Enter a=")) #20
print(type(a)) #<class 'int'>
b=int(input("Enter b=")) #23
c=a+b
print("addition =",c)  #43

#............................................................

#To calculate area of rectangle 

len=eval(input("Enter the 1st value:")) #8
bre=eval(input("Enter the 2nd value:")) #2
area=len*bre
print("area of rectangle =",area) #16

#............................................................

#To calculate area of circle

r=eval(input("Enter the value: ")) #20
area=3.14*r*r
print("Area of circle is:",area) #1256.0

#........................................................................

#To accept 3 subjects marks and calculate its sum and percentage.

sub1=eval(input("Enter 1st sub marks:")) #90
sub2=eval(input("Enter 2nd sub marks:")) #90
sub3=eval(input("Enter 3rd sub marks:")) #90
sum=sub1+sub2+sub3 
print("Total sum is:",sum) #270

per=(sum*100)/300
print("Total per is:",per) #90.0

#..........................................................................

#To calculate simplee intrest/compound intrest

p=eval(input("Enter Principal amount :")) #80000
n=eval(input("Enter number of years :")) #3
r=eval(input("Enter rate of interest :")) #8
interest=(p*n*r)/100
print("Simple Interest is:",interest) #19200.0

compund_interest=p * ((1 + (r / 100)) ** n) - p
print("compund inerest is:",compund_interest) #20776.96000000000006

#..............................................................................

#To calculate volume of cone

r=eval(input("Enter radius of cone: ")) #25
h=eval(input("Enter height of cone: ")) #14
volume_of_cone=(1/3)*3.14*r*r*h
print("Volume of Cone: ",volume_of_cone) #9158.33333333333332

#...............................................................................

#swapping of 2 numbers

a=eval(input("Enter first number: ")) #24
b=eval(input("Enter second number: ")) #67
temp=a
a=b
b=temp
print("After swapping,first number:",a,"second number:",b) #67 24

#................................................................................