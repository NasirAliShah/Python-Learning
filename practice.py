a = [1,2,3]
b = a
c = a.copy
b.append(4)
c.append(5)

print(a)

a = [1,2,3,4]

# a will be [1,2,3,4]
also the c.append(5) will give the error because copy built in object has no attribute append.

the difference between is and == .
"is" is checking if the two variables are the same object in memory.
"==" is checking if the two variables have the same value.

a = [1,2,3]
b = [1,2,3]
a==b will be True because these 2 variables have the same value
but a is b will be False because it targets to 2 different object location

# what is wrong with this code? 
def func(lst=[]):
    lst.append(1)
    return lst
whenever you append the new value the previous list will be updated 

def func(lst=None):
    if lst is None:
        lst = []
    lst.append(1)
    return lst

x = 10
def func():
    print(x)
    x = 5
func()

the x = 5 will give the error because it is checking the local variable scope and it is defined after the print statment

# write a function using *args:
# returns product of all numbers
def product_numbers(*args):
    product = 1
    for arg in args:
        product *= arg
    return product

# why is dictionary lookup fast?
because it is working on indexing
# what is hashability?
# hashable objects are immutable objects 
# hashable objects can be used as keys in a dictionary

# why can't we use list as dictionary key?
# because list is mutable and it doesn't has the key value pair properties.

# difference between iterator and iterable?
# iterator is an object that can be iterated upon, it implements __iter__ and __next__ methods
# iterable is an object that can be iterated upon, it implements __iter__ method
def gen():
    yield 1
    yield 2

g = gen()

print(next(g))
print(next(g))
print(next(g))

on the thrid print it will give stopIteration


because generators are using indexing to fetch the data

# Difference between
# instance method : these methods are of the class methods and it will be accessed using the object attribute which created from class.
# class method: these methods are directly accessible wihtout creating the object of the class
# static method: these methods don't need either the class or object it is called directly

# What is the purpose of __init__?
# __init__ is a special method that is called when an object is created from a class.
# It is used to initialize the attributes of the object.

# what does a decorator do?
# it modifies the behaviour of another functions while don't change the original function code


def log(func):
    def wrapper(a,b):
        print("calling")
        return a+b
    return wrapper

# fixed version
def log(func):
    def wrapper(a,b):
        print("Calling")
        result = func(a,b)
        return result
    return wrapper

# What is aync/await?
# async/await is used for asynchronous programming
# async is used to define a coroutine
# await is used to wait for a coroutine

# Why is async important in FastAPI?
# FastAPI uses async/await to handle multiple requests concurrently without blocking the event loop