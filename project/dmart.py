#....................................................................................................

# D-MART Management System

#....................................................................................................

db={1:"milk",2:"rice",3:"oil",4:"sugar",5:"choco"}
price={1:35,2:135,3:300,4:90,5:50}

items=[]
qu=[]
print("Welcome to D-MART ")
while True:
    print("""
          1.milk
          2.rice
          3.oil
          4.sugar
          5.choco""")
    i=int(input("Enter your items: "))
    q=int(input("Enter your quantity: "))
    items.append(i)
    qu.append(q)
    print(items)
    print(qu)
    c=input("Do you want to continue y/n")
    if c=='n':
        print("Bill")
        print("-"*105)
        print("{:^20}|{:^20}|{:^20}|{:^20}|{:^20}".format("Sr.No","Items","Quantity","price","Amount"))
        print("_"*105)
        t=0
        for i in range(len(items)):
            print("{:^20}|{:^20}|{:^20}|{:^20}|{:^20}".format(i+1,db[items[i]],qu[i],price[items[i]],qu[i]*price[items[i]]))
            t=t+qu[i]*price[items[i]]
            cgst=(t*9)/100
            sgst=(t*9)/100
            netamount=t+cgst+sgst
            print("-"*105)
            print(f"{'Total (without tax)':<30}:{t:.2f}")
            print(f"{'GST (9%)':<30}:{cgst:.2f}")
            print(f"{'SGST (9%)':<30}:{sgst:.2f}")
            print(f"{'Net Payable Amount':<30}:{netamount:.2f}")
            print("-"*105)
            print("Your Total Bill= ",netamount)

#.............................................................................................................        