#.....................................................................

# set :- comm sep value within a {}
#  s1={val1,val2,val3,.....,valn}

s1={10,20,30,40}
print(s1) #{10,20,30,40}
print(type(s1)) #<class 'set'>

l=[10,20,30,40]
print(type(l)) #<class 'list'>

t=(10,20,30,40)
print(type(t))  #<class 'tuple'>

s1={10,34.7,True,3+4j,(10,20,30)}
print(s1)

s1={10,20,30,40,20,40,50}
print(s1)

#......................................................................

# How to insert element in set

# add()---insert in element in set
# varname.add(values)

fruites={'mango','banana','apple'}
fruites.add('cherry')
print(fruites)

#........................................................................

# update()---to add multiple elements in set merging/concatention--join
# updation is not possible

fruites={'mango','banana','apple','cherry'}
color={'red','yellow','blue'}
fruites.update(color)
print(fruites)

#..........................................................................

# Delete elements

# remove()---if element is not present in set then remove() throw error
# varname.remove(value)

fruites={'mango','banana','apple','cherry'}
fruites.remove('cherry')
print(fruites)
# fruites.remove('orange')
# print(fruites)

#...........................................................................

# discard()---remove an element from a set if it is a member

# unlike set.remove(),discard() method does not raise
# an exception when an element is missing from the set

fruites={'mango','banana','apple','cherry'}
fruites.discard('cherry')
print(fruites)
fruites.discard('orange')
print(fruites)

#..........................................................................

# pop()----
# varname.pop()

fruites={'mango','banana','apple','cherry'}
delete=fruites.pop()
print(delete) #apple
print(fruites)

#..........................................................................

#clear()---empty set

fruites={'mango','banana','apple','cherry'}
fruites.clear()
print(fruites)

#.........................................................................

# Create a empty set and data elements to it

s=set()
print(s)
b={10,20,30}
s.update(b)
print(s)

#........................................................................

# union()---return a new set with elements from the set and all others

s1={10,20,30,40}
s2={10,20,50,60}
s3=s1.union(s2)
print(s3)

#..................................................................................

# intersecion()---return a new set with elements common to the set and all others

s4=s1.intersection(s2)
print(s4)

#....................................................................................

# difference()----will return a new set that will contain only the items from the first set

set1={'mango','banana','apple'}
set2={'microsft','apple','google'}
set3=set1.difference(set2) #set1-set2
print(set3)

#........................................................................................

# symmetric difference()---

set5=set1.symmetric_difference(set2)
print(set5)

#........................................................................................

#difference_update()
#symmetric_difference_update()
#issuperset()
#issubset()

#......................................................................................