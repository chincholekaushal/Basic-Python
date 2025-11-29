#.................................................................................

student={'rollno':1,'name':'aryan','age':20,'city':'pune'}
print(student)
print(type(student)) #<class 'dict'>

#................................................................................

s={10,23.56,True,'john'}
print(type(s))  #<class 'set'>

#...............................................................................

#How to access values-

#varname['key]

print(student['name']) #aryan
print(student['age']) #20
print(student['city'])#pune

#.................................................................................

#create a dictionary of employee

employee={'name':'yash','age':30,'department':'it','salary':34000}
print(employee)

#..................................................................................

#empty dictionary

emp={}

#...................................................................................

#how to add key and values in dictionary
# dictname['key']=value

emp['id']=101
emp['name']='blake'
emp['dept']='comp'
emp['sal']=50000
print(emp)

#.....................................................................................

student={'rollno':1,'name':'aryan','age':20,'city':'pune'}
student['marks']=56
student['mob']=9856432301
print(student) #{'rollno': 1, 'name': 'aryan', 'age': 20, 'city': 'pune', 'marks': 56, 'mob': 9856432301}


#.........................................................................................

#update values

student['age']=21
student['city']='mumbai'
print(student)#{'rollno':1,'name':'aryan','age':21,'city':'mumbai','marks': 56, 'mob': 9856432301}

#...............................................................................................

#dictionary contains list

numbers={'even':[2,4,6,8] ,'odd':[3,5,7,9]}

#...............................................................................................

#to display even elements

print(numbers['even']) #[2,4,6,8]
print(numbers['odd']) #[3,5,7,9]

#...............................................................................................

#create a dictionary using state and city

states={'Maharashtra': ['Mumbai', 'Pune', 'Nagpur'],
        'Karnataka': ['Bangalore', 'Mysore', 'Mangalore'],
        'Tamil Nadu': ['Chennai', 'Coimbatore', 'Madurai']}
print("Cities in Maharashtra:", states['Maharashtra'])
print("Cities in Karnataka:", states['Karnataka'])
print("Cities in Tamil Nadu:", states['Tamil Nadu'])


#..................................................................................................

#nested dictionary-   dictionary contains another dictionary

mobile={'apple':{'iphone13':{  },'iphone14':{   }},
        'samsung':{'A21':{  },'A22':{   }   }}

mobile={'apple':{'iphone13':{'camera':'64px','ram':'12gb','price':1000000  },
                 'iphone14':{'camera':'72px','ram':'18gb','price':900000    }},
        'samsung':{'A21':{'model':'sam123','ram':'4gb','camera':'12px'  },
                   'A22':{'model':'sam124','ram':'8gb','camera':'18px'}   }}

print(mobile['apple'])
print(mobile['apple']['iphone13'])
print(mobile['apple']['iphone13']['camera'])
print(mobile['samsung']['A22']['ram'])


#......................................................................................................

#update value
mobile['samsung']['A22']['ram']='12gb'
print(mobile)

#.......................................................................................................

#nested dictionary  ---car

car = {
    'ford': {'mustang': {'year': 2020, 'airbags': 2, 'color': 'red'},
             'endavour' : {'year': 2021, 'airbags': 2, 'color': 'blue'}},
    'toyota': {'fortuner': {'year': 2022, 'airbags': 2, 'color': 'black'},
               'innova': {'year': 2023, 'airbags': 2, 'color': 'white'}},
    'honda': {'city': {'year': 2021, 'airbags': 2, 'color': 'silver'},
                'jazz': {'year': 2020, 'airbags': 2, 'color': 'grey'}}
}
print(car)

#.........................................................................................................