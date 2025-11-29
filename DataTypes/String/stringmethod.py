#...........................................................................

# len():- to calculate length of the string
# syntax=len(variable_name)

#1) Claculate the length of string

course="python"
print("length of the string=",len(course)) #6

institute="kiran academy"
print(len(institute)) #13

#.............................................................................

#2) To calculute length of string without string len().

text="kiran academy"
length=0
for i in text:
    length=length+1
print("length of the string:",length) #13

#..............................................................................

#3) Reverse of a string without using slicing

text="python"
print("Reverse string=",course[::-1])
for i in range(5,-1,-1):
    print(text[i],end="")  #nohtyp

text="kiran academy"
l=len(text)
for i in range(l-1,-1,-1):
    print(text[i],end="") #ymedaca narik

#..................................................................................

#4) To check string is palindrome or not

# str="madam","nitin","amruta"
# rev="madam","nitin","aturma"

str=input("Enter your string= ")
if str==str[::-1]:
   print("The string is a palindrome.") #nitin
else:
    print("The string is not a palindrome.")  


#.....................................................................................

#5) To check string is anagram or not.

str1="slient"
str2="listep"
print(sorted(str1))
print(sorted(str2))
if sorted(str1)==sorted(str2):
     print("string is anagram ")
else:
     print("string is not anagram ")

#......................................................................................

#upper()---to convert string into uppercase
#var_name.upper()

course="python"
print("Uppercase= ",course.upper()) #PYTHON

#......................................................................................

#lower()---to convert string into lowercase
#var_name.lower()

course="PYTHON"
print("lowercase= ",course.lower()) #python

#........................................................................................

#title()---word start with uppercase char and all remaining

course="Python class"
print(course.title()) #Python Class

#........................................................................................

#captalized()----make the first char have upper case and the rest lower case

course="Python class"
print(course.capitalize()) #Python class

#........................................................................................

#split(seprator)
# splits  the string into a list based on a seprator

str="python is a dynamic language"
print(str.split(" ")) # ['python','is','a','dynamic','language']


passw="admin@123@4567 "
print(passw.split("@")) #['adimn','123','567']


#........................................................................................

#1) To count no of words

str="python is a dynamic langauge"
print("Number of words:",len(str.split(" "))) #5

#........................................................................................

#2) To display longest words

str="python is a dyanmic langauge"
sp=str.split(" ")
print(max(sp,key=len)) #langauge

#.........................................................................................

#3) To display smallest words

print(min(sp,key=len)) #a

#........................................................................................

#12) isalpha()--

str3="Admin"  #true
print(str3.isalpha())

str3="Admin123" 
print(str3.isalpha()) #false

#.........................................................................................

#13) isdigit(), isnumeric()--

str3="Admin123"
print(str3.isdigit())  #False

str3="12344"
print(str3.isdigit()) #True
print(str3.isnumeric()) #True

#..........................................................................................