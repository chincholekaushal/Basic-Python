#...........................................................

#1) Iterate list using for loop

l=[10,22,33,40,55]
for i in l:
    print(i) 

#.............................................................    

#2) To calculate sum of all elements- op-1+2+3+4+5

sum=0
l=[1,2,3,4,5]
for i in l:
    sum=sum+i  
print("sum=",sum) #15

#...............................................................

#3) To multiply all elements in a list

mul=1
l=[1,2,3,4,5]
for i in l:
    mul=mul*i
print("mul= ",mul) #120

#....................................................................................

#4) write a python program to sqaure of all the elements and calculate its sum.
# op-1+4+9+16+25

sum=0
l=[1,2,3,4,5]
for i in l:
    sq=i*i
    sum=sum+sq  
print("sum of square= ",sum) #55

#......................................................................................

#5) To display maximum and minimum elements.

l=[10,20,30,40,50]
print("min=",min(l)) #10
print("max=",max(l)) #50

ma=l[0]
mi=l[0]
for i in l:
    if i>ma:  
        ma=i  
    if i<mi:
        mi=i
print("Maximum element:",ma) #50
print("Minimum element:",mi) #10

#..........................................................................................


#6) To display list in reverse order.

l=[10,20,30,40,50] #[50,40,30,20,10]
print(l[: :-1]) #[50,40,30,20,10]

#.........................................................................................

#7) To sort elements in ascending and descending order.

l=[34,56,12,32,5]
l.sort()  # Sort in ascending order
print("Sorted list in ascending order: ",l)

l.sort(reverse=True)  # Sort in descending order
print("Sorted list in descending order: ",l)

#output:-
# asc=[5,12,32,34,56]
# des=[56,34,32,12,5]

#..............................................................................................

