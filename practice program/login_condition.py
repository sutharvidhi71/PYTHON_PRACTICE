username_correct=True
password_correct=True
is_blocked=True

if is_blocked == True :
    print("account is blocked")
elif username_correct==True and password_correct ==True :
    print("welcome")
else: 
    print("invalide credentials")


# for:- username_correct=True
#       password_correct=True
#       is_blocked=False

    # output------
    # welcome

# for:- username_correct=True
#       password_correct=True
#       is_blocked=True

    #   output-----
    #   account is blocked
