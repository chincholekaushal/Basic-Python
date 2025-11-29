#...........................................................................................................

#1) strip()- Return a copy of the string with leading(begining) and trailing(ending) whitespace removed.

str="Hello world"
print(str.strip())

#...........................................................................................................
#2) replace()-
#  syntax-replace(old,new)

str="hello world"
print(str.replace('hello','good'))  #good world

#..........................................................................................................

#3) join(iterable)
# Joins elements of an iterable (like a list) into a string with a separator.

words=["Python","is","fun"]
print(" ".join(words))  #"Python is fun"

pass1=["john","blake","martin"]
print("-".join(pass1))  #john-blake-martin

#............................................................................................................

#1) Write a python program to check enter password and confirm password is equal or not.

password=input("Enter password= ")
confirm=input("Enter confirm password= ")
#print(type(password))  #<class 'str'>
if password==confirm:
    print("password and confirm password is equal")
else:
     print("password and confirm password is not equal")

#...........................................................................................................  

#2) To count no of uppercase and lowercase character

str="Kiran Academy"  
upper=0
lower=0
for ch in str:
     if(ch.isupper()):
          upper=upper+1  
     elif(ch.islower()):
         lower=lower+1  
print("no of uppercase=",upper) 
print("no of lowercase=",lower)   #uppercase-2 lowercase=10

#..............................................................................................................

#3) count no of character ,no of digits and no of special symbols

str="Admin@1234"
chr=0
digit=0
special=0
for ch in str:
     if ch.isalpha():
          chr=chr+1
     elif ch.isdigit():
          digit=digit+1
     else:
          special=special+1
print("no of charactrs=",chr)
print("no of digites=",digit)
print("no of special symbols=",special)

#.................................................................................................................

#4)To count no of vowels and consonent in a given string

str="kaushal chinchole"  #vowels= [a e i o u = 2]  [consonent = 3 ]
l=len(str)
vowels=0
consonent=0
for i in range(l):
     if (str[i]=='a' or str[i]=='e' or str[i]=='i' or str[i]=='o' or str[i]=='u'):
          vowels=vowels+1
     else:
          consonent=consonent+1
print("Vowels count= ",vowels)
print("Consonent count= ",consonent)  

#................................................................................................................