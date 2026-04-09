# Functions in python

def my_function():
    print("Hello from a function")

# my_function()

temp1 = 77
celisus1 = (temp1 - 32) * 5/9
# print(celisus1)

temp2 = 99
celsius2 = (temp2 - 32) * 5/9
# print(celsius2)

def find_celius(temp):
    return (temp -32) * 5/9

# print(find_celius(77))
# print(find_celius(99))

def chec_even_odd(number):
    if number % 2 == 0:
        return "Even"
    elif number %2 ==1:
        return "Odd"
# print(chec_even_odd(11))

def default_arguments(x, y=50):
    print(x)
    print(y)
# default_arguments(5)

def keyword_argumetns(fname, lname):
    print(fname, lname)

# keyword_argumetns(fname = "Nasir", lname="Shah")
# keyword_argumetns(lname="Shah", fname="Nasir")

# Takes *args as a tuple
# Takes **kwargs as a dictionary
def arbitary_argument(*args, **kwargs):
    print("Non keyword arguments, tuple, *args")
    for arg in args:
        print(arg)
    print("Keyword arguments, dicitonary, **kwargs")

    for key, value in kwargs.items():
        print(f"{key} = {value}")

tuple1 = ("Hey", "Nasir Shah")
dict1 = {
"name":"nasir",
 "age":30, "id":1
}
arbitary_argument(*tuple1,**dict1 )

def add_item(item, lst=[]):
    lst.append(item)
    return lst

# print(add_item(1))
# print(add_item(2))

def add_item(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst


print(add_item(1))
print(add_item(2))

x = "global"

def outer():
    x = "enclosing"
    
    def inner():
        x = "local"
        print(x)
    
    inner()

outer()


def func(a, b=5):
    return a+b
# print(func(5))

def func1(lst=None):
    if lst is None:
        lst = []
        lst.append(1)
    return lst

# print(func1())
# print(func1())


x = 10

def func():
    x = 5
    print(x)

func()
# print(x)

def func2(*args):
    total = 0
    for arg in args:
        total += arg
    return total

# print(func2(2,3,4,5))

def func3(**kwargs):
    for key, value in kwargs.items():
        print(key, value)

# print(func3(name= "nasir", age= 23))

def add_user(user, users=None):
    if users is None:
        users = []
        users.append(user)
    return users

# print(add_user("Nasir"))
# print(add_user("Shah"))

def func4(lst=[]):
    lst.append(1)
    return lst

print(func4())
print(func4())
print(func4())

def func5(lst=None):
    if lst is None:
        lst = []
        lst.append(1)
    return lst

print(func5())
print(func5())
print(func5())

def add_user1(user, users=None):
    if users is None:
        users = []
        users.append(user)
    return users
print(add_user1("nasir"))
print(add_user1("ali"))
print(add_user1("shah"))


x = 10

def outer():
    x = 20
    
    def inner():
        print(x)
    
    inner()

outer()

def poistion_argument(*args):
    return sum(args)

print(poistion_argument(5,6,7))

def func(**kwargs):
    print(kwargs)

func(a=1, b=2)

def func():
    print(5)

result = func()
# print(result)

def add_numbers(nums=None):
    if nums is None:
        nums = []
    for i in range(3):
        nums.append(i)
    return nums
# print(add_numbers())
# print(add_numbers())

def reverse_list(lst):
    i=0
    j = len(lst) -1
    while( i < j):
        [lst[i], lst[j]] = [lst[j], lst[i]]
        i +=1
        j -=1
    return lst

print(reverse_list([1,2,3,4]))


def freq_counter(strr):
    freq = {}
    for char in strr:
        if char = " ":
            continue
        freq[char] = freq.get(char, 0) + 1
    return freq

print(freq_counter("hello world"))

def find_duplicates(lst):
    seen = set()
    duplicates = set()
    
    for num in lst:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)
    
    return list(duplicates)



print(find_duplicates([1,2,3,2,4,1]))

def safe_get(d, key):
    return d.get(key, "Not Found")

def add_items(item, lst=None):
    if lst is None:
        lst = []
    lst.append(item)
    return lst
print(add_items(1))

def sum_all(*args):
    return sum(args)

print(sum_all(2,3,4))

def count_even_odd(lst):
    even = 0
    odd = 0
    for num in lst:
        if(num%2 ==0):
            even +=1
        elif(num%2 ==1):
            odd +=1
    return {"even": even, "odd": odd}
count_even_odd([2,3,4,5,6])

x = 10
def func():
    print(x)
    # x = 5

func()

a = [1,2,3]
b = a
c = a.copy()

b.append(4)
c.append(5)

print(a)

def remove_duplicates(lst):
    duplicates = []
    for char in lst:
        if lst.count(char) >1:
            if char in duplicates:
                duplicates.append(char)
    return duplicates
        

