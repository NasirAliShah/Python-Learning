def exce():
    try:
        x=int("abc")
    except ValueError:
        print("Invalid input")
exce()

try:
    x = 10 / 0
except ZeroDivisionError:
    print("Cannot divide by zero")
finally:
    print("Always runs")


def my_decorater(func):
    def wrapper():
        print("Start")
        func()
        print("End")
    return wrapper

@my_decorater
def my_function():
    print("inside function")
print(my_function())

def log(func):
    def myinner(x,y):
        print("Calling add")
        return x+y
    return myinner

@log
def add(a,b):
    print("heelo")
print(add(2,3))
# def arg_decorator(func):
#     def myinner(x,y):
#         print("Calling add")
#         return x+y
#     return myinner
# @arg_decorator
# def myfunction(a,b):
# print(myfunction(2,3))
    
def log(func):
    def wrapper(a,b):
        print("Calling add")
        result = func(a,b)
        print("Result", result)
        return result
    return wrapper

@log
def add(a,b):
    return a+b

print(add(2, 3))

def divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        print("Cannot divide by zero")
        return None

print(divide(3,0))

with open("file.txt") as f:
    data = f.read()