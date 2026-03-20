contacts=[]
#add contact
def add_contact():
    name=input("Enter your name:")
    phone=int(input("Enter your phone no:"))
    email=input("Enter your email:")
    contact={"Name":name,"phone":phone,"email":email}
    contacts.append(contact)
    print("Contact added successfully")
    print(contact)
#view contacts
def view_contact():
    if not contacts:
        print("Contact not found")
    else:
        for i,contact in enumerate(contacts,1):
            print(f"contact{i}")
            print("Name:",contact["Name"])
            print("Phone:",contact["phone"])
            print("Email:",contact["email"])
#search contact
def search_contact():
    searching_name=input("Enter the searcher name:")
    found=False
    for contact in contacts:
        if contact["Name"].lower()==searching_name.lower():
            print("Contact found!!!!!!")
            print("Name:",contact["Name"])
            print("phone:",contact["phone"])
            print("Email:",contact["email"])
            found=True
            break    
    if not found:
        print("Contact not found")
#Delete contact
def delete_contact():
    name=input("Enter name to delete:")
    found=False
    for contact in contacts:
        if contact["Name"].lower()==name.lower():
            contacts.remove(contact)
            print("Contact deleted")
            found=True
            break
    if not found:
        print("Contact not found")
            
        
#main menu
while True:
    print("\n1.Add contact")
    print("2.View contact")
    print("3.search contact")
    print("4.remove contact")
    print("5.Exit")
    choice=int(input("Enter your choice:"))
    if choice==1:
        add_contact()
    elif choice==2:
        view_contact()
    elif choice==3:
        search_contact()
    elif choice==4:
        delete_contact()
    elif choice==5:
        print("Good bye")
        break
    else:
        print("Invalid choice!!")   
 