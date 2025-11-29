#.............................................................................

students={101:{"name":"Sunny","marks":85},
          102:{"name":"Kaushal","marks":98}}

#.............................................................................

# Add Student → Insert a new record with roll, name, and marks.

students[103]={'name':"ketan","marks":92}
students[104]={'name':"sachin","marks":75}
print(students)

#..............................................................................

# Update Student → Modify marks (or name if needed).

#marks
students[101]["marks"]=75
students[104]["marks"]=90
print(students)

#name
students[101]["name"]="vishal"
print(students)

#................................................................................

# Delete Student → Remove a record by roll number.

del students [101]
print(students)

#..................................................................................

# Search Student → Find details of a student by roll number.

print(students[102])

#..................................................................................

# Display All Students → Show all records neatly.

print(students)

#...................................................................................

# 1)Write a Python program to sum all the items in a dictionary.

product={'mobile':20,'laptop':10,'mouse':50,'book':40}
total=sum(product.values())
print("Sum of all items: ",total)

#....................................................................................

# 2)Write a Python program to all multiply the items in a dictionary.

product={'mobile':20,'laptop':10,'mouse':50,'book':40}
total_product=1
for value in product.values():
    total_product*=value
print("Multiplication of all items: ",total_product)


#.....................................................................................

# 3)write a Python program to Convert two lists into a dictionary

keys=['name','age','city']
values=['Alice',25,'New York']
dict=dict(zip(keys,values))
print("Dictionary: ",dict)

#.......................................................................................

# 4)Write a Python script to print a dictionary where the keys are numbers between 1 and n (both included) and the values are square of keys.

n=5 
squares={i: i**2 for i in range(1, n+1)}
print("Dictionary of squares: ",squares)

#.......................................................................................
