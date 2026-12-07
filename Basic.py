#Main Login Page
users={}

def signup():
    print("\n---Sign Up---")

    user_name = input("Enter Username:")
    Password  = input("Enter Password:")
    Confirm_Password = input("Confirm Password:")
    if user_name in users:
     print("Username Already Exist!")
    elif Password != Confirm_Password:
     print("Password doesn't match!")
    else:
      users[user_name] = Password
      print("Account Created Successfully!")

def login():
    print("\n---Login---")

    user_name = input("Enter Username:")
    Password = input("Enter Password:")
    if user_name in users:
     if users[user_name] == Password:
       print("Login Successfully!")
       print("Welcome",user_name)
     else:
      print("Password Incorrect")
    else:
     print("Username not found!")

def Forget_Password():
    print("\n---Forget Password---")
    user_name = input("Enter Username:")

    if user_name in users:
     new_password= input("Enter new Password:")
     Confirm_password=input("Confirm Password:")
    
     if new_password == Confirm_password:
       users[user_name] = new_password
       print("Password Updated Successfully!")
     else:
       print("Password Doesn't Match!")
    else:
         print("Password doesn't Match!")


while True:
    print("\n---User Aunthentication")
    print("1. Sign Up")
    print("2. Login")
    print("3. Forget Password")
    print("4. Exit")
    
    choice = input("Enter Your Choice:")
    if choice =="1":
        signup()
    elif choice == "2":
        login()
    elif choice =="3":
        Forget_Password()
    elif choice == "4":
        print("ThankYou!")
        break
    else:
        print("Invalid Choice")