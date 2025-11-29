#.......................................................................................

#Exercise 1: Add a list of elements to a set

set={1,2,3}
list=[3,4,5]
set.update(list)  
print(set)  

#.......................................................................................

# Exercise 2: Return a new set of identical (common) items from two sets

set1={1,2,3}
set2={2,3,4}
common=set1.intersection(set2)
print(common)   

#........................................................................................

# Exercise 3: Get only unique items from two sets

unique_items=set1.symmetric_difference(set2)   
print(unique_items) 

#.........................................................................................

# Exercise 4: Update the first set with items that don't exist in the second set

set1={1,2,3}
set2={2,3,4}
set1.update(set2-set1)      
print(set1)          

#.........................................................................................

# Exercise 5: Remove items from the set at once

set={1,2,3,4,5}
set.difference_update({2, 4})   
print(set) 

#..........................................................................................

# Exercise 6: Return a set of elements present in Set A or B, but not both

A={1,2,3}
B={3,4,5}
result=A.symmetric_difference(B)
print(result)                

#..................................................................................................

# Exercise 7: Check if two sets have any elements in common. If yes, display the common element

set1={1,2,3}
set2={3,4,5}
common=set1.intersection(set2)
if common:
    print("Yes, common elements are:",common)
else:
    print("No common elements.")

#.................................................................................................

# Exercise 8: Update set1 by adding items from set2, except common items

set1={1,2,3}
set2={3,4,5}
set1.symmetric_difference_update(set2)   
print(set1)  

#.................................................................................................

# Exercise 9: Remove items from set1 that are not common to both set1 and set2

set1={1,2,3}
set2={2,3,4}
set1.intersection_update(set2)           
print(set1)                     

#.................................................................................................