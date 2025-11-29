#.......................................................................................

#1) keys()-it returns list of keys

student={"rollno":1,"name":"john","city":"pune"}
for i in student.keys():
    print(i)

#.......................................................................................

#2) values()-it returns list of values

for i in student.values():
    print(i)

#.......................................................................................

#3) items()- it return tuple of list of key and value pair

for i in student.items():
    print(i)

#.......................................................................................

#1) Write a Python program to sum all the items in a dictionary.

marks={'sub1':67,'sub2':56,'sub3':45,'sub4':77}
total=0
for i in marks.values():
    total=total+i            
print("total=",total)

t=sum(marks.values())
print("sum of marks=",t)

#........................................................................................

#2) Write a Python program to all multiply the items in a dictionary.

mul=1
for i in marks.values():
    mul=mul*i             
print("mul=",mul)

#.........................................................................................

#3) write a Python program to Convert two lists into a dictionary

k=["One","Two","Three","Four","Five"]
v=[1,2,3, 4,5]
d=dict(zip(k,v))
print(d)

#............................................................................................

#4) Write a Python script to print a dictionary where the keys are numbers between 1 and n (both included) and the values are square of keys.
# d={1:1,2:4,3:9,4:16,5:25}

d={}  
for i in range(1,6):
    d[i]=i*i  
print(d)

#..............................................................................................

#5) Write a Python script to merge two Python dictionaries.

emp1={"Name" : "Ram" , "Age" : 23}
emp2={"City" : "Salem", "Gender" : "Male"}
emp1.update(emp2)
print(emp1)

#.............................................................................................

#6) Display Maximum and minimum values

marks={'sub1':67,'sub2':56,'sub3':45,'sub4':77}
print("max=",max(marks.values()))
print("min=",min(marks.values()))

#............................................................................................

#7) To display subjects whose marks is greater than 60

marks={'sub1':67,'sub2':56,'sub3':45,'sub4':77}
d={}
for sub,score in marks.items():
    if score>60:
        print(sub,":",score )
        l={sub:score}
        d.update(l)
print(d)

#............................................................................................

#8) To display students who lives in pune

emp={'john':'mumbai','blake':'pune','tiger':'delhi','joe':'pune'}
e={}
for name,city in emp.items():
    if city=='pune':
      print(name,":",city)
      l={name:city}
      e.update(l)
print(e)

#...........................................................................................

#9) Write a Python program to filter the height and weight of students, 
# which are stored in a dictionary.
# Original Dictionary:
# {'Cierra Vega': (6.2, 71), 'Alden Cantrell': (5.9, 65), 'Kierra Gentry': (6.0, 68),
# 'Pierre Cox': (5.8, 66)}
# Height > 6ft and Weight> 70kg:
# {'Cierra Vega': (6.2, 71)}

dict2= {'Cierra Vega': (6.2, 71), 'Alden Cantrell': (5.9, 65), 
        'Kierra Gentry': (6.0, 68), 'Pierre Cox': (5.8, 66)}
stud={}
for i,j in dict2.items():
    h,w=j
    if h>6 and w>70:
        print(h,":",w)
        stud[i]=j
print(stud)


#.........................................................................................

#10)Write a Python script to sort (ascending and descending) a dictionary by value.

marks={'sub1':67,'sub2':56,'sub3':45,'sub4':77}
asc=sorted(marks.values())#[45, 56, 67, 77]
print(asc)

desc=sorted(marks.values(),reverse=True)
print(desc)

# asc = sorted(marks.values())
# asckey = sorted(marks.keys())
# dict1 = dict(zip(asckey , asc))
# print(dict1)

#..........................................................................................

#11) Counting Word Frequency in a String
#This program counts the frequency of each word in a given string.

text = "hello world hello everyone welcome to the world of programming"
word_counts = {}
word=text.split()
print(word)

for i in word:
    if i not in word_counts.keys():
        word_counts[i]=1
    else:
        word_counts[i]=word_counts[i]+1
print(word_counts)


#............................................................................................