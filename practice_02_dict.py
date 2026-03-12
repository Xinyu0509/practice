user = {"name":"luobo","age":"22","city":"shanghai"}

user["email"] = "luobo@example.com"

print(user.keys())
print(user.values())

for key,value in user.items():
    print(f"{key}:{value}")