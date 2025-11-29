#..................................................................................................

# Hospital Management Syetem

#..................................................................................................

hospital={}
while True:
    print("""
          1. Add Patient
          2. Display Patients
          3. Update Patient
          4. Delete Patient
          5. Exit""")
    ch=int(input("Enter choice= "))

    if ch==1:
        details={}
        pid=int(input("Enter patient ID= "))
        name=input("Enter patient name= ")
        age=int(input("Enterpatient age= "))
        disease=input("Enter patient disease= ")
        doctor=input("Enter doctor name= ")

        details["name"]=name
        details["age"]=age
        details["disease"]=disease
        details["doctor"]=doctor

        hospital[pid]=details
        print("Patient added successfully!")

    elif ch==2:
        print("-"*105)
        print("{:^20}|{:^20}|{:^20}|{:^20}|{:^20}|".format("ID","Name","Age","Disease","Doctor"))
        print("-"*105)
        for pid in hospital:
          print("{:^20}|{:^20}|{:^20}|{:^20}|{:^20}|".format(pid,hospital[pid]["name"],hospital[pid]["age"],hospital[pid]["disease"],hospital[pid]["doctor"] ))

    elif ch==3:
        pid=int(input("Enter patient ID to update = "))
        if pid in hospital:
            print("""1.Name
                     2.Age
                     3.Disease
                     4.Doctor""")
            ch2=int(input("Enter choice="))
            if ch2==1:
                na=input("Please enter patient new name=")
                hospital[pid]["name"]=na
                print("record updated successfully ")
            elif ch2==2:
                ag=int(input("Please enter patient new age="))
                hospital[pid]["age"]=ag
                print("record updated successfully ")
            elif ch2==3:
                dis=input("Please enter patient new disease=")
                hospital[pid]["disease"]=dis
                print("record updated successfully ")
            elif ch2==4:
                doc=input("Please Enter patient new doctor=")
                hospital[pid]["doctor"]=doc
                print("record updated successfully ")
            else:
                print("Invalid choice")
            print("Record updated successfully!")
        else:
            print("Patient not found!")

    elif ch==4:
        pid=int(input("Enter patient ID to delete= "))
        if pid in hospital:
            del hospital[pid]
            print("Patient deleted successfully!")
        else:
            print("Patient not found!")

    elif ch==5:
        print("Exiting...")
        break

    else:
        print("Invalid choice, try again!")


 #..............................................................................................       
