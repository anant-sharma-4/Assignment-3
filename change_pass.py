import store as s
def change_password():
    if s.logged==True:
        prev_pass=input("Enter your current password:")
        if prev_pass == s.user_pass[s.logged_user]:
            new_pass=input("Enter new password:")
            s.user_pass[s.logged_user]=new_pass
        else:
            print("The entered password doesn't match")
    else:
        print("Please login first")