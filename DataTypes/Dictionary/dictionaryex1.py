#..........................................................................................

#1) convert two listes into a dictionary

keys=["name","age","city"]
values=["Kaushal",21,"Pune"]
dict=dict(zip(keys,values))
print(dict)

#...........................................................................................

#2) merge two python dictionaries into one

dict1={"name":"Kaushal","age":21}
dict2={"city":"Pune","marks":95}
dict1.update(dict2)
print(dict1)

#............................................................................................

#3) print the value of key "history" from the below dictionary

marks={"math":85,"history":92,"science":88}
print("History marks:",marks["history"])

#............................................................................................

#4) initialize dictionary with default values

dict={"name":0,"age":1,"city":2}
print(dict)

#............................................................................................

#5) create a dictionary by extracting the keys from a given dictionary

stu={"name":"Kaushal","age":21,"city":"Pune"}
dict={"name":11,"age":12,"city":13}
print(dict)

#............................................................................................

#6) delete a list of keys from a dictionary

dict={"name":"Kaushal","age":21,"city":"Pune","marks":95}
del dict["age"]
del dict["marks"]
print(dict)

#............................................................................................

#7) check if a value exists in a dictionary

dict = {"name":"Kaushal","age": 21,"city":"Pune"}
print(21 in dict.values())

#.............................................................................................

#8) rename key of a dictionary

dict={"name":"Kaushal","age":21,"city":"Pune"}
dict["location"]=dict["city"]
del dict["city"]
print(dict)

#..............................................................................................

#9) get the key of a minimum value from the follwing dictionary

marks={'sub1':56,'sub2':35,'sub3':66,'sub4':89}
print("min=",min(marks.values()))

#..............................................................................................

#10) change value of a key in a nested dictionary

dict={"student":{"name":"Kaushal","age":21,"marks":{"math": 85,"history":92}}}
dict["student"]["marks"]["history"]=95
print(dict)

#.............................................................................................