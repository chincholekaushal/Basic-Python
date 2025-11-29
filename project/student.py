#....................................................................................................

# Student Management System

#....................................................................................................

db={1:{"name":"sunny","marks":68,"course":"python","city":"pune"}}
while True:
    print("""
              1.Create record
              2.display record
              3.Update record
              4.Delete record
              5.Display Search Score
              6.Display Search Name 
              7.Display Max & Min Marks
              8.Display students with marks >=60""")
    ch=int(input("Enter your choice= "))
    if ch==1:
        detalis={}
        rollno=int(input("Enter your roll number= "))
        name=input("Enter your name= ")
        marks=int(input("Enter your marks= "))
        course=input("Enter your course= ")
        city=input("Enter your city= ")

        #var[key]=value
        detalis['name']=name
        detalis['marks']=marks
        detalis['course']=course  
        detalis['city']=city
        db[rollno]=detalis

    elif ch==2:
        print("-"*106)
        print("{:^20}|{:^20}|{:^20}|{:^20}|{:^20}|".format("rollno","name","marks","course","city"))
        print("-"*106)
        for rollno in db:
            print("{:^20}|{:^20}|{:^20}|{:^20}|{:^20}|".format(rollno,db[rollno]["name"],db[rollno]["marks"],db[rollno]["course"],db[rollno]["city"]))  
    elif ch==3:
        rollno=int(input("Enter rolln0= "))         
        print("""1.Name
                 2.marks
                 3.course
                 4.city""")
        ch=int(input("Enter ch= "))
        if ch==1:
            un=input("Please enter new name =")
            db[rollno]['name']=un
            print("record updated successfully ")
        elif ch==2:
            um=input("Please enter new marks =")
            db[rollno]['marks']=um
            print("record updated successfully ") 
        elif ch==3:
            uc=input("Please enter new course =")
            db[rollno]['course']=uc
            print("record updated successfully ")  
        elif ch==4:
            c=input("Please enter new city =")
            db[rollno]['city']=c
            print("record updated successfully ") 
        else:
            print("Please enter valid  choice")            
    elif ch==4:
        rollno=int(input("Enter rollno= "))
        del db[rollno]
        print("Recors deleted successfully")
    elif ch==5:
        print("-"*106)
        m=int(input("Enter marks= "))
        for r,d in db.items():
            if d["marks"]==m:
                print(r,d)
                print("-"*106)     
    elif ch==6:
        print("-"*106)
        n=input("Enter name= ") 
        for r,d in db.items():
          if d["name"]==n:
           print(r,d)
           print("-"*106)
    elif ch==7:
        print("-"*106)
        marks_list=[d["marks"] 
        for d in db.values()]
        print("Max marks= ",max(marks_list))
        print("Min marks= ",min(marks_list)) 
        print("-"*106)
    elif ch==8:
        print("-"*106)
        for r, d in db.items():
         if d["marks"]>=60:
          print(r,d)
          print("-"*106)                        
    else:
        print("Pelase enter valid choice") 


#......................................................................................................