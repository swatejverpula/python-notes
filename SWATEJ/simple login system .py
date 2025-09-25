correct_username = "mintu"
correct_Password = "password"

for attempts in range(3):
    username = input ("enter the username:")
    password = input ("enter the password:")
    
    if username == correct_username and password == correct_Password:
        print(" logon successfully")
        break
        
    else:
        print("ivalied username or password . try again")
        
else:
    print("too many failed attempts.access denide")