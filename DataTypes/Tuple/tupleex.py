#..................................................................................

#1) create a list containing the names of five different fruites

fruites=["Apple","Banana","Grapes","Mango","cherry"]
print(fruites)

#....................................................................................

#2) add a new fruites to the list at end

fruites=["Apple","Banana","Grapes","Mango","cherry"]
fruites.append("Orange")
print(fruites)

#.....................................................................................

#3) remove one fruit from index number 2

fruites=["Apple","Banana","Grapes","Mango","cherry"]
fruites.pop(2)
print(fruites)

#......................................................................................

#4) access and print the third friut in the list

fruites=["Apple","Banana","Grapes","Mango","cherry"]
print("The third fruit is:",fruites[2])

#......................................................................................

#5) create a tuple contaning three different colors

colors=("Red","Green","Blue")
print(colors)

#......................................................................................

#6) convert the tuple into list
 
colors=("Red","Green","Blue")
list=list(colors)
print(list)

#......................................................................................

#7) add all elements from tuple to list

fruites=["Apple","Banana","Grapes"]
colors=("Red","Green","Blue")
fruites.extend(colors)
print(fruites)

#.......................................................................................

#8) check length of list and tuple

print("Length of fruites list :",len(fruites))
print("Length of colors tuple",len(colors))

#.......................................................................................

#9) check the size of list and tuple

from sys import getsizeof
print("Size of fruites list :",getsizeof(fruites))
print("Size of colors tuple :",getsizeof(colors))

#.......................................................................................

#10) check memory location of list and tuple

print("Memory of fruites list :",type(fruites))
print("Memory of colors tuple :",type(colors))

#.......................................................................................





