# 01 Semantics
# example 1

x = 5     
y = 3      
z = x + y
print(z)

def average(a, b, c):
  return (a + b + c) / 3

print(average(4, 6, 8))



# 01
x = 5     
y = 3      
z = x + y
print(z)


# 02
x = 5
y = 3 
def double(x):
  return(x) * 2
z = double(x) + y
print(z) 


# 03
w = 5
h = 6

def area(w, h):
    return w * h

result = area(w, h)
print(result)


# 04
False


# 02 Grammer

if x > 5:
  print("big")

# 01

# answer: B


# 02

x = 5

if x > 3:
    print("hi")

# will not run anything becasue of invalid error



# 03

# while loops must have while in it with a condition of something being true.
# it will continue until the condition is false or a break is hit. it must have
# a colon afer stating the condition of the while loop

# 04

# python requires it becasue it is easeir to read for a human but C++
# using it because it uses less space




# 03 Recursion

# example 1

def say_hello(n):
    if n == 0:
        print()
        return
    print("hello")
    say_hello(n-1)

say_hello(3)

# example 2

def factorial(n):
  if n == 0:
    return 1
  return n * factorial(n-1)


print(factorial(5))
print(factorial(3))

# 01

# 5, 4, 3, 2, 1, Done!


# 02

# they both print 1


# 03

def say_hello(n):
    if n == 0:
        print()
        return
    print("hello")
    say_hello(n-1)

say_hello(5)


# 04

# when n == 0
# an error apears



# 04 Higher-Order Fns

# example 1
def say_hello(name):
  return "hello, " + name

def greet_person(name, greet_func):
  return greet_func(name)

result = greet_person("Alice", say_hello)
print(result)

# emxample 2
numbers = [1, 2, 3, 4,]

def double(x):
  return x * 2

result = list(map(double, numbers))
print(result)

result2 = list(map(lambda x: x * 2, numbers))
print(result2)

# 01

def add_one(x):
  return x + 1

result = list(map(add_one,[10,20,30]))
print(result)


# 02

def apply(func, value):
  return func(value)

def double(x):
  return x * 2

result = apply(double, 5)
print(result)


# 03

sort = sorted(["banna", "apple", "kiwi"], key=len)
print(sort)

# this sorts the list by length of work

# 04

# double (function) is the way in which the action is being executed
# double (calling) is executing the function with specific numbers or words



# 05 ADTs

# example 1

class Person:
  def __init__(self, name, age):
    self.name = name
    self.age = age

p = Person("Alice", 20)
print(p.name)
print(p.age)

# example 2

from enum import Enum

class TrafficLight(Enum):
  RED = "red"
  YELLOW = "yellow"
  GREEN = "green"

light = TrafficLight.RED
print(light)

if light == TrafficLight.RED:
  print("Stop!")
elif light == TrafficLight.GREEN:
  print("Go!")


# 06 Expression Trees
import ast


code = "5 + 3 * 2"
tree = ast.parse(code)

print(ast.dump(tree, indent=2))


# 07 Type Checking

x = 5
x = "helo"
x = 3.14

print("age: " + str(25))


# 08 Mutable State

fruits = ["apple", "banna"]
fruits.append("cherry")
fruits[0] = "avocado"
print(fruits)

name = "Alice"

name = "bob"
print(name)


# 09 Mutable State

a = [1, 2, 3]
b = a.copy()
b.append(4)
print(a)

# 10 Currying


def add(a, b):
  return a + b

print(add(3, 4))



def add_curried(a):
  def step2(b):
    return a + b
  return step2

print(add_curried(3)(4))


add5 = add_curried(5)

print(add5(5))
print(add5(20))


# 11 Callbacks


names = ["charlie", "Al", "Bob"]

print(sorted(names))

print(sorted(names, key=len))



# 12 CPS

# normal style


def add(a, b):
  return a + b

print(add(3, 4))



# cps style


def add_cps(a, b, k):
  k(a + b)

add_cps(3, 4, print)







