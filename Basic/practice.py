name, age = input("Enter your name and age: ").split();
print("Hello,", name, ": age=", age)
age = int(age)

if age >= 18:
    print("Eligible for voting.")
elif age < 18:
    print('not eligible for voting.')
else:
    print("give proper age value")
    
print("uday", end="@")
print("varmora")
print("a", "b", "c", sep='')
print(f"Hello {name}...........")
print("Hello %s" %name)

a = "global variable"
def f():
    global a
    a = "change global variable inside fn"
    print(a)
f()
print(a)

list1 = [1,2,3]
tuple1 = tuple([1,2,3])
tuple2 = (7,8,9)
print(type(tuple1))
print(type(tuple2))

# number = 2
# match number:
#     case 1:
#         print("number is 1.")
#     case 2:
#         print("number is 2.")
#     case _:
#         print(f"number is {number}.")

itr_obj = iter(list1)
while True:
    try:
        num = next(itr_obj)
        print(num)
    except StopIteration:
        break
    
def fun(fun1, arg):
    return fun1(arg)

def square(x):
    return x ** 2

print(fun(square, 5))

def fun2(*args):
    for arg in args:
        print(arg)

fun2(1,2,3,4,5)

def fun3(**kwargs):
    for k, val in kwargs.items():
        print(f"{k}: {val}")
        
fun3(name="Uday Varmora", age=22)

class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    
    def greet(self):
        print(f"Hello {self.name}. Your age is {self.age}.")
        
person = Person("Jayraj", 21)
person.greet()

def f():
    global s
    s += 'GFG'
    print("Inside Function", s)

s = "I love Geeksforgeeks"
f()

def fun1(a): # outer function
    
    def fun2(): # inner function
        print(a)
        # return a
    return fun2  # returning function without parentheses

closure_func = fun1("Hello, Closure!")
closure_func()  # inner function remembers 'a'
# print(f"----------: {closure_func}")


def process_data(data):    
    def stripFn():
        return [item.strip() for item in data]
    return stripFn()
print(process_data(["  abc  ", "   def "]))


def decorator(fn):
    def newFn():
        print("Before function")
        fn()
        print("after function")
    return newFn

@decorator
def greet():
    print("Good Morning!")

greet()

def add_class_name(cls):
    cls.class_name = cls.__name__
    return cls

@add_class_name
class Person:
    pass

print(Person.class_name)

class Employee:
    raise_amount = 1.05
    
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
    
    @classmethod
    def set_raise_amount(cls, amount):
        cls.raise_amount = amount

Employee.set_raise_amount(1.10)
print(Employee.raise_amount)

class Circle:
    def __init__(self, radius):
        self._radius = radius
    
    @property
    def radius(self):
        return self._radius
    
    @radius.setter
    def radius(self, new_radius):
        if(new_radius >= 0):
            self._radius = new_radius
        else:
            raise ValueError("radius can't be negative")
    
    @property
    def area(self):
        return 3.14 * (self._radius ** 2)

c = Circle(5)
print(c.radius)
print(c.area)
c.radius = 10
print(c.radius)
print(c.area)

