import store as s
import random 
def add_q():
    if s.logged_user == 'admin':
        category=input("Enter a category in which you want to add the question into(DSA/DBMS/PYTHON):")
        added_q3=input("Enter your question here:")
        a3=input("Enter the answer to the above question:")
        s.questions[category].append([added_q3,a3])

def quiz():
    if s.logged == True:
        res1,res2,res3=0,0,0
        tq1,tq2,tq3=0,0,0
        print("Let's start the quiz")
        cat=input("Select a category (DSA/DBMS/PYTHON):")
        
        if cat=='DSA':
            rno=random.randint(0,len(s.questions['DSA'])-1)
            print(s.questions['DSA'][rno][0])
            tq1+=1
            answer=input('Choose the option(1/2/3/4):')
            if s.questions['DSA'][rno][1]==answer:
                res1+=1
        elif cat=='DBMS':
            rno=random.randint(0,len(s.questions['DBMS'])-1)
            print(s.questions['DBMS'][rno][0])
            tq2+=1
            answer=input('Choose the option(1/2/3/4):')
            if s.questions['DBMS'][rno][1]==answer:
                res2+=1
        elif cat=='PYTHON':
            rno=random.randint(0,len(s.questions['PYTHON'])-1)
            print(s.questions['PYTHON'][rno][0])
            tq3+=1
            answer=input('Choose the option(1/2/3/4):')
            if s.questions['PYTHON'][rno][1]==answer:
                res3+=1
        else:
            print("Enter a valid category!!!")
        
        res1+=s.result[s.logged_user]['DSA'][1]
        res2+=s.result[s.logged_user]['DBMS'][1]
        res3+=s.result[s.logged_user]['PYTHON'][1]
        tq1+=s.result[s.logged_user]['DSA'][0]
        tq2+=s.result[s.logged_user]['DBMS'][0]
        tq3+=s.result[s.logged_user]['DBMS'][0]
        s.result[s.logged_user]['DSA'] = [tq1, res1]
        s.result[s.logged_user]['DBMS'] = [tq2, res2]
        s.result[s.logged_user]['PYTHON'] = [tq3, res3]

    else:
        print("Please login first")

def scores():
    if s.logged==True:
        print(f"Enrollment No:{s.details[s.logged_user]['enrollment_no']}")
        print(f"DSA: {s.result[s.logged_user]['DSA'][1]}/{s.result[s.logged_user]['DSA'][0]}")
        print(f"DBMS: {s.result[s.logged_user]['DBMS'][1]}/{s.result[s.logged_user]['DBMS'][0]}")
        print(f"PYTHON: {s.result[s.logged_user]['PYTHON'][1]}/{s.result[s.logged_user]['PYTHON'][0]}")
    else:
        print("please login first")