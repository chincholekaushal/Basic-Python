#......................................................................

#1) Add a list of elements to a set

set={'mango','banana','apple'}
list=['red']
set.update(list)
print(set)

#.......................................................................

#2) Return a new set of identical (common) items from to sets

set1={10,20,30,40}
set2={30,40,50,60}
common=set1.intersection(set2)
print(common)

#........................................................................

#3) Get only unique items from two sets

unique=set1.symmetric_difference(set2)
print(unique)

#........................................................................

#4) Update the first set with items that don't exist in the second set

set1.difference_update(set2) 
print(set1)

#.......................................................................

#5) Remove items from  the set at once

s={10,20,30,40}
s.clear()
print(s)

#......................................................................


#6) Return a set of element present in set A or B,but not both

set4=set.symmetric_difference(set2)
print(set4)

#........................................................................

#7) Check if two sets have any elements in common
#if yes ,display the common elements

set1={'mango','banana','apple'}
set2={'microsft','apple','google'}
set3=set1.intersection(set2)
print(set3)

#.........................................................................

#8) Update set1 by adding items from set2,expect common items

set1={'mango','banana','apple'}
set2={'microsft','apple','google'}
set1.symmetric_difference_update(set2)
print(set1)

#..........................................................................

#9) Remove items from set1 that are not common to both set1 and set2

set1.intersection_update(set2)
print(set1)

#...........................................................................
