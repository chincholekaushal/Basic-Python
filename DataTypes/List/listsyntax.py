#...............................................................
# 1)list is collective data type.

# 2)comma separated values within a [ ]

# syntax=
# varname=[val1,vla2,val3,..... valn]

# for eg=
l=[10,20,30,40,50]
print(l)
print(type(l)) #<class 'list'>

#..................................................................

# 3)list is a heterogenous collection of elements

list=[10,25.67,True,2+3j,89,'john']
print(list)

#....................................................................

# 4)list is mutable.--- changeable----insert/update/delete

l=[10,20,30,40,50]
l[1]=100
print(l) #[10,100,30,40,50]

#......................................................................

# 5)it allowed duplicate elements.

l=[10,20,30,20,10,40,50]
print(l)

#.........................................................................

# 6)it is ordered.---- indexing  ---
# 7)heterogenous collection of elements where insertion order is preserved

#...........................................................................

l=[10, 20, 30, 40, 50,'john',45.67]     
print(l[3])  #40
print(l[-4]) #40
print(l[-2]) #john
print(l[1]) #20
print(l[-6]) #20

#...........................................................................

l=[10,20,30,[44,55,66,['john',True,56.78]],89,100]

print(l[2]) #30
print(l[3]) #[44, 55, 66, ['john', True, 56.78]]

print(l[-3]) #[44, 55, 66, ['john', True, 56.78]]
print(l[3][1]) #55
print(l[-3][-3]) #55

print(l[3][2]) #66
print(l[-3][-2]) #66

print(l[3][3][0]) #john
print(l[-3][-1][-3]) #john

print(l[3][3][2]) #56.78
print(l[-3][-1][-1]) #56.78

#.............................................................................
