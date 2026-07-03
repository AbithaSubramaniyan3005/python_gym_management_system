class GymMember:
    def __init__(self, member_id, name, age, plan, fee):
        self.member_id = member_id
        self.name = name
        self.age = age
        self.plan = plan
        self.fee = fee

    def display(self):
        print("\n----- Member Details -----")
        print("Member ID :", self.member_id)
        print("Name      :", self.name)
        print("Age       :", self.age)
        print("Plan      :", self.plan)
        print("Fee       :", self.fee)


members = []

while True:
    print("\n===== GYM MANAGEMENT SYSTEM =====")
    print("1. Add Member","\n2. View Members")
    print("3. Search Member")
    print("4. Update Fee")
    print("5. Delete Member")
    print("6. Exit")
    choice = int(input("Enter Choice: "))
    if choice == 1:
        member_id = int(input("Enter Member ID: "))
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))
        plan = input("Enter Plan (Monthly/Quarterly/Yearly): ")
        fee = int(input("Enter Fee: "))
        member = GymMember(member_id, name, age, plan, fee)
        members.append(member)
        print("Member Added Successfully!")
    elif choice == 2:
        if len(members) == 0:
            print("No Members Found!")
        else:
            for member in members:
                member.display()
    elif choice == 3:
        search_id = int(input("Enter Member ID to Search: "))
        found = False
        for member in members:
            if member.member_id == search_id:
                member.display()
                found = True
                break
        if not found:
            print("Member Not Found!")
    elif choice == 4:
        update_id = int(input("Enter Member ID: "))
        found = False
        for member in members:
            if member.member_id == update_id:
                member.fee = int(input("Enter New Fee: "))
                print("Fee Updated Successfully!")
                found = True
                break
        if not found:
            print("Member Not Found!")
    elif choice == 5:
        delete_id = int(input("Enter Member ID: "))
        found = False
        for member in members:
            if member.member_id == delete_id:
                members.remove(member)
                print("Member Deleted Successfully!")
                found = True
                break
        if not found:
            print("Member Not Found!")
    elif choice == 6:
        print("Thank You!")
        break
    else:
        print("Invalid Choice!")
