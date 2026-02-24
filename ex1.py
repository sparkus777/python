def add(a, b):
    print(f"apply {a} + {b}")
    return a + b

def subtract(a, b):
    print(f"vichitanie {a} - {b}")
    return a - b 

def multiply(a, b):
    print(f"umnojenie {a} * {b}")
    return a * b

def divide(a, b):
    print(f"delenie {a} / {b}")
    return a / b 


print("davaite sdelaem neskoliko vichislenie s pomoshiu function")

age = add(30, 5)
height = subtract(190, 4)
weight = multiply(35, 2)
iq = divide(250, 2)

print(f"Vozrast: {age}, rost: {height}, ves: {weight}, iq: {iq}")


x = float(input('vvedite x: '))
y = float(input('vvedite y: '))

resualt = add(x, y)

print(f"rezultat = {resualt}")