#...........................................................................................

#1) Create a dictionary named with the follwing information name,age and garde

student={"Name":"sunny","Age":24,"Grade":"A+"}
print(student)

#............................................................................................

#2) Access a value the student dictionary ,print the value associated with the key"grade"

print(student["Grade"])

#..............................................................................................

#3) Add a key value pair add a new key "school"with a value of your choice to the student dictionary"

student["school"]="Jay Hind school"
print(student)

#................................................................................................

#4) upadte a value change the value of the "age" key in the student dictionary to a new number

student["Age"]=21
print(student)

#.................................................................................................

#5)delete a key remove the "grade" key from the dictionary

del student["Grade"]
print(student)

#.................................................................................................

#6) loop through dictionary loop through the dictionary and print each key and its corresponding values

for key,value in student.items():
    print(key,":",value)

#...................................................................................................

#7) check if the key "name" exists in the dictionary 
   
print("Name" in student)

#.................................................................................................

#8) dictionary length print the number of key values pairs in the dictionary

print("Number of key values pairs:",len(student))

#...................................................................................................

#8) create a copy the student dictionary and name it student copy

copy=student.copy()
print("Student Copy:",copy)

#....................................................................................................

#9) create a dictionary named classroom that contains two student is a dictionary with keys : "name" and  "age"
classroom = {"student1":{"name":"Kaushal","age":21},
             "student2":{"name":"Sunny","age":20}}
print(classroom)

#......................................................................................................

