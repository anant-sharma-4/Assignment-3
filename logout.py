import store as s
def logout():
    s.logged=False
    s.logged_user=""
    print('Logged out successfully')