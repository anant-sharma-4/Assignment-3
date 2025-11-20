import store as s
import quiz as q
import logout as lo

def admin():
    if s.logged_user=='admin':
        response = input('''
        Choose option:
        1. Add question
        2. Main Menu
        3. Exit

            select option 1/2/3: ''')
        if response == '1':
            q.add_q()
        elif response == '2':
            admin()
        elif response == '3':
            lo.logout()
            return
        else:
            print("Please enter a valid choice")


def login():
    user_name=input("Enter your username:")
    pass_word=input("Enter your password (if you forgot the password, enter 'F'):")

    #forgot password:
    if pass_word == 'F':
        q=next(iter(s.sec_det[user_name]))
        print(q)
        security_ans=input("Enter the answer of this question for login:")
        if s.sec_det[user_name][q] == security_ans:
            s.logged=True
            s.logged_user=user_name
            print("Logged in successfully")
            return

    else:
        #for admin: 
        if user_name=='admin' and pass_word=='admin123':
            s.logged=True
            s.logged_user='admin'
            admin()
            
        else:
            #for users:
            for u,p in s.user_pass.items():
                if user_name==u and pass_word==p:
                    s.logged=True
                    s.logged_user=user_name
                    print("Logged in successfully")
                    print(f"Welcome {s.details[user_name]['first_name']}")
                    return None
        print('First register or check username and password')
