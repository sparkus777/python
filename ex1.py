def print_two(*args): #ukazivaem mnojestvo parametrov
    arg1, arg2 = args #prisvoenie peremenim arg1,arg2 znacheniye args
    print(f"arg1: {arg1}, arg2: {arg2}") #vivod arg1 i arg2

def print_two_again(arg1, arg2):
    print(f"arg1: {arg1}, arg2: {arg2}")    

def print_one(arg1):
    print(f"arg1: {arg1}")

def print_none():
    print("ya empty")

print_two("mihail","artem")
print_two_again("mihail", "artme")
print_one("first")
print_none()