#..........................................................................

#1) to find out greater number among 3 numbers

a=int(input("Enter your 1st number :"))
b=int(input("Enter your 2nd number :"))
c=int(input("Enter your 3rd number :"))
if a>b and a>c:
    print("A is a greater")
elif b>a and b>c :
    print("B is a greater") 
elif c>a and c>b:
    print("C is a greater")   
else:
    print("Please enter the valid number")     

#..........................................................................


#2) to enter 5 subject marks and calculate sum and percentage

sub1=int(input("Enter your 1st subject marks :"))
sub2=int(input("Enter your 2nd subject marks :"))
sub3=int(input("Enter your 3rd subject marks :"))
sub4=int(input("Enter your 4th subject marks :"))
sub5=int(input("Enter your 5th subject marks :"))
sum=sub1+sub2+sub3+sub4+sub5
print("Total sum is :",sum)

per=(sum*100)/500
print("Total percentage is:",per)

if per>=75:
    print("First class  with destination")
elif per>=60:
    print("First claas")  
elif per>=50:
    print("Second class")  
elif per>=35:
    print("Pass") 
else:           
    print("Fail")

#..........................................................................


#3) To accept basic salary of employee
# if bs is greater than 10000 then 
# hra - 10% of bs
# ta= 5% of bs
# bonus=2400
# otherwise
# hra = 5% of bs
# ta=1200
# bonus=1000
# then calculate netsal of employee
# netsal=bs+hra+ta+bonus

bs=int(input("Enter your basic salary :"))
if bs>10000:
    hra=bs*10/100
    ta=bs*5/100
    bonus=2400
else:
    hra=bs*5/100
    ta=1200
    bonus=1000
netsal=bs+hra+ta+bonus
print("Hra :",hra,"Ta :",ta,"bonus :",bonus)        
print("Net salary :",netsal)


#..........................................................................
