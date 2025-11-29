#..................................................................................

#1) append()- to insert element at last index.
# syntax- varname.append(value)

l=[10,20,30,40,50]
l.append(45)
print(l)  #[10,20,30,40,50,45]

l.append(100)
print(l) #[10,20,30,40,50,45,100]

#.....................................................................................

l=[11,222,33,["john",45,67],900]

l.append("martin")
print(l) #[11,222,33,['john',45,67],900,'martin']
print(l[3]) #['john',45,67]
 
l[3].append("tiger")
print(l) #[11,222,33,['john',45,67,'tiger'],900,'martin']

#........................................................................................

l=[11,222,33,['john',45,67,'tiger',[100,200,300,["anuja","pooja"]]], 900,'martin']
print(l[3])
l[3][-1].append(400)
print(l) 

#.........................................................................................

#2) extend()- multiple element can be added in a list using extend()

l=[10,20,30,40,50]
l.extend([100,200,300])
print(l)

#...........................................................................................

# Concatinate a list ,nerging ,join 2 list

name=["john","martin","tiger"]
marks=[45,89,67]
name.extend(marks)
print(name) #['john','martin','tiger',45,89,67]

#...........................................................................................

#3) insert()-to insert element at particular index.
# varname.insert(indexno,value)

l=[10,20,30,40,50]
l.insert(3,55)
print(l) #[10,20,30,55,40,50]

l=[11,222,33,['john',45,67,'tiger',[100,200,300,["anuja","pooja"]]],900,'martin']
l[3].insert(4,"yash")
print(l) #[11,222,33,['john',45,67,'tiger','yash',[100,200,300,['anuja','pooja']]],900,'martin']  

#.................................................................................................

#How to delete elemenst from a list

#1) remove()-Raises ValueError if the value is not present
#syntax-varname.remove(value)

l=[10,20,30,40,50]
l.remove(40)
print(l) #[10,20,30,50]

# l.remove(100)
# print(l)#-Raises ValueError if the value is not present

#.....................................................................................................

l=[11, 222, 33, ['john',45,67,'tiger',[100,200,300,["anuja","pooja"]]],900,'martin']
print(l[3][4][3]) #["anuja","pooja"]

l[3][4][3].remove("anuja")
print(l) #[11,222,33,['john',45,67,'tiger',[100,200,300,["pooja"]]],900,'martin']

#.........................................................................................................

#2) pop()-Remove and return item at index (default last).
# Raises IndexError if list is empty or index is out of range.

# syntax:- varname.pop(indexno)

l=[10,20,30,40,50]
l.pop(1)
print(l) #[10,30,40,50]

#l.pop(10) #IndexError: pop index out of range
#print(l)

#...........................................................................................................

#3) del()-
# syntax:- del varname[index]

l=[10,20,30,40,50]
del l[1]
print(l) #[10,30,40,50]
# del l[10]
# print(l)

#.............................................................................................................