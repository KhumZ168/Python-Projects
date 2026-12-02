print("------WELCOME TO STUDY PLANNER------")

subject_name=[]
session=[]

running = True
while running:
    print("\n Menu: \n 1. Add Subject \n 2. View Subjects \n 3. Add Session \n 4. View Study Statistics \n 5.End")
    
    usr = int(input("Please select an option: "))
    
    if usr > 5:
        print("Please choose a numbered option from the menu")
    elif type(usr) is str:
        print("Please enter a number")
    
    if usr == 1:
        add_sub = input("Please enter the name of the subject: ")
        if add_sub in subject_name:
            print("Subject has already been added")
        else:
            subject_name.append(add_sub)
            print("Subject has been added! :)")
    elif usr == 2:
        print("\n".join(subject_name))
     
    elif usr == 3:
         sub = input("What subject did you study: ")
         time = input("\nHow long did you study: ")
         if sub in subject_name:
             session.append(f"{sub} : {time}")
             print("Good work keep it up!")
         else:
             print("Subject is not recorded")
    elif usr == 4:
         print("\n".join(session))
         print(f"You have had {len(session)} sessions")
    elif usr == 5:
         print("Thank you have a nice day!")
         break
    