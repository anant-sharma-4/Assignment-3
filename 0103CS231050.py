import store as s
import registeration as r
import login as l
import show_profile as sp
import update_profile as up
import logout as lo
import quiz as q
import change_pass as c

def terminate():
    print("Thanks for choosing LNCT")
"""
def main():
    print("Welcome in LNCT")
    response=input('''
                choose option:
                1.   
                   ''')
"""
def user():
    print("Welcome in LNCT")
    while True:
        response = input('''
        Choose option:
        1. Registration
        2. Login
        3. Profile
        4. Update profile
        5. Attempt Quiz
        6. View Scores                 
        7. Change password
        8. Logout
        9. Main Menu
        10. Exit

        Select option 1/2/3/4/5/6/7/8/9/10: ''')

        if response == '1':
            r.register()
        elif response == '2':
            l.login()
        elif response == '3':
            sp.show_profile()
        elif response == '4':
            up.update_profile()
        elif response == '5':
            q.quiz()
        elif response == '6':
            q.scores()
        elif response == '7':
            c.change_password()
        elif response == '8':
            lo.logout()
        elif response == '9':
            continue
        elif response == '10':
            terminate()
            break
        else:
            print("Invalid Choice, Please select correct option")


user()            