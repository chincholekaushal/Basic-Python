#...................................................................................

#1) find the numbers that are greater than 10

l=[45,12,6,8,9,25,11]
gr=[] 
for num in l:
    if num>10:
        gr.append(num)
print(gr) #[45,12,25,11]

#....................................................................................

#2) To display even and odd numbers in a list

l=[45,12,6,8,9,25,11]
even=[]  
odd=[]   
for num in l:
    if num % 2==0:
        even.append(num)
    else:
        odd.append(num)
print("even Numbers list= ",even)
print("odd Numbers list=",odd)

#.........................................................................................

#3) To display  square of even and cube of  odd numbers in a list.

list = [45,12,6,8,9,25,11]
even = []
odd = []
for i in list:
    if i % 2 == 0:
        even.append(i**2)
    else:
        odd.append(i**3)
print("Even Number List is:",even)
print("Odd Number List is:",odd)

#...........................................................................................

#4)	Write a Python program to count the number of strings from a given list of strings. The string length is 2 or more and the first and last characters are the same.
# Sample List : ['abc', 'xyz', 'aba', '1221',"nitin"]
# Expected Result : 3

l=['abc','xyz','aba','1221','nitin']
count=0
for i in l:
    if len(i)>=2 and i[0]==i[-1]:
        count+=1
print("result",count)

#............................................................................................

#5) Write a Python program to clone or copy a list.

list1 = ['abc','xyz','aba','1221','nitin']
new_list = []
new_list.append(list1)
print(new_list)

lis=[1,2,3,4,5]
copied=lis.copy()  
print("List:",lis)
print("copied list:",copied)

#..............................................................................................

#6) Write a Python function that takes two lists and returns True if they have at least one common member.

a=[20,30,40]
b=[50,20,30]
common=False
for i in a:
    if i in b:
        common=True
        break
print("return value :",common)    

#.............................................................................................

#7) Write a Python program to print a specified list after removing the 0th, 4th and 5th elements.
# Sample List : ['Red', 'Green', 'White', 'Black', 'Pink', 'Yellow']
# Expected Output : ['Green', 'White', 'Black']

lis=['Red','Green','White','Black','Pink','Yellow']
del lis[5]
del lis[4] 
del lis[0] 
print("OP: ",lis)

#................................................................................................

#8)	Write a Python program to get unique values from a list. 
#To remove duplicate elements in a list

# l=[1,2,2,3,4,4,5,"mayur","mayur"]
# unique=list(set(l))
# print(unique)

l=[10,20,30,40,50,60,10,10,20,40]
rm=[]
for i in l:
    if i not in rm:
        rm.append(i)
print(rm)


#..................................................................................................