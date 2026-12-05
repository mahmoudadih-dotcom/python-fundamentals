user = {
    "name":"",
    "age":"",
    "email":""
}
name_input=input("Enter your Name : \n ")
user["name"]=(name_input)
try:
    age_input = int(input("Enter your age: "))
except ValueError:
    print("Please enter a valid number!")
else:
    user["age"] = age_input
email_input=input("Enter your email :\n")
user["email"]=(email_input)
def validate (data):
    if "name" not in data or "age" not in data or "email" not in data:
        return False
    if not  isinstance(data["name"], str):
         return False
    if data["name"].strip()=="":
        return False
    if not isinstance(data["age"], int):
         return False
    if data["age"]<= 0:
         return False
    if not isinstance(data["email"], str):
         return False
    if "@" not in data["email"]:
         return False
    if data["email"].strip() == "":
         return False
    return True

if validate(user):
    print("Valid user!")
else:
    print("Invalid user!")
