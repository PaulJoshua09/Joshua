print("hello world")

#while loop
i = 1
while i <= 5:
    print(i)
    i = i + 1

#with args - with return
def add_numbers(a,b):
    return a+b
result = add_numbers(1,2)
print(result)

#with args - without return
def add_numbers(a,b):
    print(a+b)

#without args - with return
def multiply_numbers():
    i = 4
    j = 5
    return i*j
result = multiply_numbers()
print(result)

#without args - without return
def greet():
    print("Hello Joshua! Welcome to Python!")
greet()

#for loop
for i in range(1,6):
    print(i)

