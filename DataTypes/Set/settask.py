#..............................................................................

#1) Find the size of set in python

s={1,2,3,4,5,6,7,}
size=len(s)
print("Size of the set= ",size)

#...............................................................................

#2) Iterate over a set in python

s={1,2,3,4,5,6,7,}
for i in s:
    print(s)

#...............................................................................

#3) Maximum and minimum in a set

print("Minimum= ",min(s))
print("Maximum= ",max(s))

#...............................................................................

#4) Remove items from set

s.clear()
print(s)

#................................................................................

#5) Check if two lists have at least one element common

l1=[1,2,4,5]
l2=[2,6,8,9]
s1=set(l1)
s2=set(l2)
result=s1.intersection(s2)
if len(result)==0:
    print("No common elements")
else:
    print("List contain common elements")    

#..................................................................................    

#6) To find common elements in three lists using list

l1=[1,2,4,5]
l2=[2,6,8,9]
l3=[44,3,11,2]
s1=set(l1)
s2=set(l2)
s3=set(l3)
result=s1.intersection(s2)
ans=result.intersection(s3)
print(ans)

#...................................................................................

#7) Python Find missing and additional values in two lists.

list1=[1, 2, 3, 4, 5]
list2=[2, 3, 5, 6, 7]
set1=set(list1)
set2=set(list2)
missing_values=set1-set2       
additional_values=set2-set1    
print("Missing values (in list1 but not in list2):",missing_values)
print("Additional values (in list2 but not in list1):",additional_values)

#....................................................................................

#8) Python program to find the difference between two lists.

list1=[1,2,3,4,5]
list2=[2,3,5,6,7]
diff1=list(set(list1)-set(list2))   
diff2=list(set(list2)-set(list1))  
print("Values in list1 but not in list2:",diff1)
print("Values in list2 but not in list1:",diff2)

#.....................................................................................

#9) Python Set difference to find lost element from a duplicated array

arr1=[1,2,3,4,5]     
arr2=[3,4,5,1]       
lost=set(arr1)-set(arr2)
print("Lost element:",lost)

#......................................................................................





