import os
import time

membersList = []
class membership :
    def __init__(self,first_name,last_name,id,status = "Inactive"):
        self.first_name = first_name
        self.last_name = last_name
        self.id = id
        self.status = status
    def display(self):
        print("***************************")
        print(f"** First name: {self.first_name}")
        print(f"** Last name: {self.last_name}")
        print(f"** ID membership: {self.id}")
        print(f"** Status: {self.status}")
        print("***************************")

def sign():
    first_name = input("Enter your First name:\n")
    last_name = input("Enter your Last name:\n")
    id = input("Enter your ID:\n")
    status = "active"  if input("Enter membership status or Press Enter to skip:\n") == "active" else "inactive"
    return membership(first_name,last_name,id,status)

while True:
    os.system("cls")
    print("=====================================\n  Welcome to Gym Membership Manager\n=====================================\n")
    print("1-Add a new member")
    print("2-Display all members")
    print("3-Search for a member")
    print("4-Exit")
    order = input("Enter a choice: ")
    if order =="1":
        os.system("cls")
        new_member = sign()
        membersList.append(new_member)
        new_member.display()
        print("This member added successfully")
        continue
    elif order == "2":
        if membersList:
            os.system("cls")
            for member in membersList:
                member.display()
            input("Press Enter to Main Menu ")
            continue
        else:
            print("No members found")
            time.sleep(3)
    elif order == "3" :
        if membersList:
            os.system("cls")
            print("Search with:")
            print("1- Membership ID")
            print("2- First name")
            print("3- Membership Status")
            search_order = input("Enter you choice: ")
            founded_list = []
            if search_order == "1":
                findID = input("Enter the membership ID to search: ")
                for i in membersList:
                    if i.id == findID:
                        founded_list.append(i)
                        print("Findig members.....")
                        time.sleep(2)
                        os.system("cls")
                        print("Founded members")
                        print()
                        for object in founded_list:
                            object.display()
                input("Press Enter to Main Menu")
                continue

            elif search_order == "2":
                findName = input("Enter the first name to search: ").lower()
                for i in membersList:
                    if i.first_name.lower() == findName:
                        founded_list.append(i)
                        print("Findig members.....")
                        time.sleep(2)
                        os.system("cls")
                        print("Founded members")
                        print()
                        for object in founded_list:
                            object.display()
                input("Press Enter to Main Menu")
                continue

            elif search_order == "3":
                findstatus = input("Enter the membership status to search: ").lower()
                for i in membersList:
                    if i.status == findstatus:
                        founded_list.append(i)
                        print("Findig members.....")
                        time.sleep(2)
                        os.system("cls")
                        print("Founded members")
                        print()
                        for object in founded_list:
                            object.display()
                input("Press Enter to Main Menu")
                continue
            else:
                print("Invalid order , Please try again !!")
        else:
            print("No members found")
            time.sleep(3)
    elif order =="4":
        print("Exit .........")
        time.sleep(3)
        break
    else:
        print("Invalid order , Please try again !!")
        continue

