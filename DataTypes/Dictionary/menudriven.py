#.........................................................................................

# Menu Driven Program (Optional but Common in Tasks) Users should be able to choose what operation to perform.


def add():
    a=int(input("Enter a= "))
    b=int(input("Enter b= "))
    c=a+b
    print("Addition= ",c)

def sub():
    a=int(input("Enter a= "))
    b=int(input("Enter b= "))
    c=a-b
    print("Substraction=",c)

def mul():
    a=int(input("Enter a= "))
    b=int(input("Enter b= "))
    c=a*b    
    print("Mulatilpication=",c)

def div():
    a=int(input("Enter a= "))
    b=int(input("Enter b= "))
    c=a/b    
    print("Division=",c)  

while True:
    print(""" Menu Diriven Program
          1.Addition
          2.Substraction
          3.Mulatiplication
          4.Division
          5.Exit""")
    ch=int(input("Enter choice= "))
    if ch==1:
        add()
    elif ch==2:
        sub()
    elif ch==3:
        mul()
    elif ch==4:
        div()
    elif ch==5:
        break
    else:
        print("Please enter valid choice")                


#...............................................................................................

