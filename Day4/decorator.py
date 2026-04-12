def changecase(func):
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Hello Sally"

print(myfunction())


def changecase(func):
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Hello Sally"

@changecase
def otherfunction():
  return "I am speed!"

print(myfunction())
print(otherfunction())


def changecase(func):
  def myinner(x):
    return func(x).upper()
  return myinner

@changecase
def myfunction(nam):
  return "Hello " + nam

print(myfunction("John"))

def changecase(func):
    def myinner():
        return func().lower()
    return myinner

@changecase
def myfunction():
    return "I am nasir"
print(myfunction())


def changecase(func):
    def myinner(x):
        return func(x).upper()

    return myinner
@changecase
def myfunction(name):
    return "Hello " + name
print(myfunction("Nasir"))


def changecase(func):
  def myinner():
    return func().upper()
  return myinner

def addgreeting(func):
  def myinner():
    return "Hello " + func() + " Have a good day!"
  return myinner

@changecase
@addgreeting
def myfunction():
  return "Tobias"

print(myfunction())
def myfunction():
  return "Have a great day!"

print(myfunction.__name__)

def changecase(func):
  def myinner():
    return func().upper()
  return myinner

@changecase
def myfunction():
  return "Have a great day!"

print(myfunction.__name__)


def my_decorater(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper

@my_decorater
def say_hello():
    print("Hello")

print(say_hello())

