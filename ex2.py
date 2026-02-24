def apply(a, b): 
    res = a + b
    print(f"{a} + {b} = {res}")
    return res

def div(a, b):
    res = a / b
    print(f"{a} : {b} = {res}")
    return res

def sub(a, b):
    res = a - b
    print(f"{a} - {b} = {res}")
    return res

# Теперь всё сработает:
delenie = div(34, 100)
slojenie = apply(24, delenie)
vichitanie = sub(slojenie, 1023)

print(f"---")
print(f"rezult = {vichitanie}")
