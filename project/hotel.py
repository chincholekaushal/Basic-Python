#..................................................................................................

# Hotel management system

#..................................................................................................

db={1:"poha",2:"vadapav",3:"tea",4:"sandwich",5:"pizza"}
price={1:20,2:15,3:10,4:50,5:200}

items=[]
qu=[]

while True:
    print("""JBK HOtel
          1.poha
          2.vadapav
          3.tea
          4.sandwith
          5.pizza""")
    i=int(input("Enter your items: "))
    q=int(input("Enter your quantity: "))
    items.append(i)
    qu.append(q)
    print(items)
    print(qu)
    c=input("Do you want to continue y/n : ")
    if c=='n':
        print("Bill")
        print("-"*105)
        print("{:^20}|{:^20}|{:^20}|{:^20}|{:^20}".format("Sr.No","Items","Quantity","price","Amount"))
        print("_"*105)
        t=0
        for i in range(len(items)):
            print("{:^20}|{:^20}|{:^20}|{:^20}|{:^20}".format(i+1,db[items[i]],qu[i],price[items[i]],qu[i]*price[items[i]]))
            t=t+qu[i]*price[items[i]]
        print("Your Total Bill= ",t)     

#..........................................................................................................           