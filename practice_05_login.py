def login(username,password):
    correct_user = "admin"
    correct_pwd = "123456"

    if username == correct_user and password ==correct_pwd:
        return True
    else:
        return False

# test
print(login("admin","123456"))
print(login("test","1234567"))