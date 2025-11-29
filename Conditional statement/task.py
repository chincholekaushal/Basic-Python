#..............................................................................................................

#1) Write a python program to find the eligibility of admission for a professional course based on the 
# following criteria: Go to the editor
# Marks in Maths >=65
# Marks in Phy >=55
# Marks in Chem>=50
# Total in all three subject >=180

math=int(input("Enter marks in Math: "))
physics=int(input("Enter marks in Physics: "))
chemistry=int(input("Enter marks in Chemistry: "))
total=math+chemistry+physics
print("Total marks in three subject is:",total)
if math>=65 and physics>=55 and chemistry>=50 and total>=180:
    print("The candidate is eligible for admission.")
else:
    print("The candidate is not eligible for admission.")
    
#........................................................................................


#2) A student will not allowed to sit  in exam if his/her attendance is less than 75%.
# Take the input from user 
# Number of classes held.  
# number of classes attended
# and print 
# percentage of class attended 
# is student is allowed to sit in exam or not.

held=int(input("Enter number of classes held:"))
attended=int(input("Enter number of classes attended:"))
class_percentage=(attended/held)*100
print("Total percentage is class attendence:",class_percentage)
if class_percentage>=75:
    print("The student is allowed to sit in the exam.")
else:
    print("The student is NOT allowed to sit in the exam.")


#..............................................................................................................

#3) A company decided to give bonus of 5 % to employee .if his/her year of service is more than 5 years.
# ask user for their salary and year of service and print the net bonus amount

salary=int(input("Enter your salary: "))
years=int(input("Enter years of service: "))
if years>5:
    bonus=salary*0.05
    print("Bonus amount in employee:",bonus)
else:
    print("No bonus in employee")

#........................................................................................


#4) Accept any  city from the user and display monument of that city.
# city            monument
# Delhi            Red Fort
# Agra             Taj Mahal
# Jaipur           Jai Mahal


city=input("Enter city name: ")
if city.lower()=="delhi":
    print("Monument: Red Fort")
elif city.lower()=="agra":
    print("Monument: Taj Mahal")
elif city.lower()=="jaipur":
    print("Monument: Jai Mahal")
else:
    print("Monument not found for this city")

#...............................................................................

#5) write a python program to accept the cost price of a bike and display the road tax to be paid according to the following criteria:

# cost price(in rs)                         Tax
# >100000                                    15%
# >50000 and <=100000                        10%
# <=50000                                     5%


cost_price=int(input("Enter the cost price of the bike: "))
if cost_price>100000:
    tax=cost_price*0.15
elif cost_price>50000 and cost_price<=100000:
    tax=cost_price*0.10
else:
    tax=cost_price*0.05
print("Road Tax to be paid:", tax)

#..........................................................................


#6) Write a python program to calculate electricity bill (accept number of units from users according to the following criteria:

# unit                         Price
# First 100 units               no charge
# Next 100 units                Rs.5 per unit
# After 200 units               Rs.10 per unit

# for eg- if input unit is 350 then total bill amount is-rs2000)


units=int(input("Enter number of eletricity units : "))
if units<=100:
    bill=0
elif units<=200:
    bill=(units-100)*5
else:
    bill=(100*5)+(units-200)*10
print("Electricity Bill: Rs.", bill)

#.............................................................................


#7) Enter date is valid or not

# 29-2-2021---- invalid date
# 29-2-2024---valid
# 29-15-2024

import datetime
day=int(input("Enter day: "))
month=int(input("Enter month: "))
year=int(input("Enter year: "))
try:
    datetime.datetime(year, month, day)
    print("Valid Date")
except ValueError:
    print("Invalid Date")

#................................................................................


#8) enter character and display its ascii code

# ch=input("Enter a character: ")
# if 'a'<=ch<='z':
#     print("ASCII code of",ch,"is",ord(ch))
# else:
#     print("Please enter only a single charcter(small letter for alphabet):")  
#     print("-"*50)

ch=input("Enter a character: ")
print("ASCII code of",ch,"is",ord(ch))

#......................................................................................


#9) Enter char and print it is alphabets,digit,or special symbols

ch=input("Enter a character: ")
if ch.isalpha():
    print("It is an Alphabet")
elif ch.isdigit():
    print("It is a Digit")
else:
    print("It is a Special Symbol")

#.......................................................................................
