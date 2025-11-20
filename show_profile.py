import store as s

def show_profile():
    if s.logged==False:
        print("Please login first")
    else:
        print("Name:",s.details[s.logged_user]['first_name'],s.details[s.logged_user]['last_name'])
        print(f"Date of birth:{s.details[s.logged_user]['dob']}")
        print(f"Enrollment no:{s.details[s.logged_user]['enrollment_no']}")
        print(f"Scholar no:{s.details[s.logged_user]['scholar_no']}")
        print(f"Address:{s.details[s.logged_user]['address']}")
        print(f"Email address:{s.details[s.logged_user]['email']}")
        print(f"Contact no:{s.details[s.logged_user]['contact']}")
