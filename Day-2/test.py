# a = 10
# b = 20

# if a > b:       #false
#     print("a is small")
# elif a > 0:     #True
#     print("a is positive")
# else:
#     print("a is greater")


# """
# and: condition1 and condtion2
# or: condtion1 or condition2
# not: not condition
# """
#     #True       #True
# if a > 0 and a < b:
#     print("a")
# else:
#     print("b")

# #True          #False
# if a  > 0 or a > b:
#     print(f"a value: {a}")
# else:
#     print("end")

# c = 12    #[]

# if not c:       #c = 129
#     print("api response")
# else:
#     print("already filled")


# #True     #False    
# if a < b and a > 0 or b < 0:
#     print("success")



"""
Loops
1. for
"""
# list_1 = [1,2,3,4,5] #length = 5: 0,1,2,3,4

# for var in list_1:
#     print(var)

# services = {
#     "service1":"running",
#     "service2":"stopped",
#     "service3":"running"
# }
# # 0              1
# # (service, running)
# for key, value in services.items():
#     print(f"key: {key} and value: {value}")


"""
range(start, end) 
"""
# list2 = [1,2,3,4,5]

# for index in range(5): #0, 1, 2,3 ,4
#     print(f"{index}-{list2[index]}")


#range(start, stop, step=1)
# for i in range(1, 10, 2):
#     print(i)
# 0--1--2         jump- - 
# 1, 2, 3, 4 ..., 9 , 10  


"""
while()

while condition:
    Block
    condition = False
"""

# attempt = 1     #1 -> 2-> 3->4
# while attempt <=3:
#     print(f"checking server response - {attempt}")
#     attempt = attempt * 2



"""
break
"""
# for i in range(5):      #0 -> 4: 0,1,2,3,4
#     if i == 2:
#         print("oops value is 2")
#         break
#     print(f"value: {i}")


"""
continue
"""

# for i in range(10): #0->9
#     if i%2 == 0:
#         print("even number")
#         break
    # print(f"odd number: {i}")
# s   s   s   s   s
# 1 2 3 4 5 6 7 8 9 - continue
#   b -------------


"""
Function
"""

def function_name():
    print("hello world")

# function_name()

# #sdlkncslkdnfsd

# function_name()

# #sldnfdsklnf

# function_name()


# def function2(a:int, b :float):   #parameter
#     print(f"a: {a}")
#     print(f"b: {b}")


# a = 100
# b = 20.4
# # function2(b, a)    #positional arguments


# #keyword arguments
# function2(b=b, a=a)


"""
return
"""

# def func(a, b)->int:
#     print(a+b)    

# func(10,20)
# print(func(10, 20))
# a = 10

# print(id(a))

# #default parameters
# def func(a, b=100):
#     return a+b

# a = 23
# print(func(a, 200))


# a = 1   #global
# b = 2 
# #variable scope: Local and GLobal
# def function2():
#     c = 10      #local

#     return a+b+c


# print(function2())
# print(a)
# print(b)




status = "starting" #global

def update_status():
    global status
    status = "running"
    print(status)   #running

def print_status():
    pass


def report_status():
    pass



# status = update_status()
# print(status)   #running


# #*args, *kwargs


# def func(*args):
#     print(type(args))

# func(name="sda")


# def func(a,b):
#     pass
# func(1,2,3)




"""
Error handling
"""


#FileNotFoundError
# print("starting")
# try:
#     file = open("not_avail.txt", "r")
# except Exception as e:
#     print(f"skip this file due to: {e}")

# print("rest of the code")


# try:
#     server_count = int(input("enter the count: "))

# except ValueError:
#     print("Error: Please enter a valid number")

# else:
#     print(f"Server count: {server_count}")

# finally:
#     print("closing...")


# def function(a, b):
#     if a < 0:
#         raise ValueError
#     return a+b

# try:
#     function(-1,  3)
# except ValueError:
#     print("a cannot be -ve")



"""
try - try the block
except - handle the error
else-
finally 

raise: 
"""



# class Animal:
#     pass

# dog = Animal()
# print(type(dog))



"""
__new__()
__init__(): 

"""

class Animal:
    typ_of_anime = "Animal" #class variable
    def __init__(self, name):
        self.name = name    #instance state

    def sound(self, sound): #method/member function
        self.sound = sound
        print(f"{self.name} sounds: {sound}")

    def rename(self, new_name):
        self.name = new_name

dog = Animal("Rocky")

"""
__new__(): object->cls Animal store memory -> ref dog var
__init__(): initialize the value to the object
"""

print(dog.name)


cat = Animal("michan")

print(dog.sound("bark"))
print(cat.sound("meow"))
print(dog.__repr__())
print(dog.rename("Gaddhu"))
print(dog.name)

a = int(3)

"""
int, str, list, dict, tuple, set
"""


"""
function- global
method/member function- class member, object behavior
static method
"""


"""
func1
func2
clas 1
clas2
"""

# class Server:
#     @staticmethod
#     def validate_name(name):
#         return name.startswith("web-")
    
# print(Server.validate_name("web-01"))



# class Example:
#     name = "Web"

#     def __init__(self):
#         pass

# a1 = Example()
# print(a1.name)
# a2 = Example()
# print(a2.name)



"""
1. Inheritance-> child to parent
2. Encapsulation -> state+behavior
3. Abstraction -> Interface
4. Polymorphism -> 
"""


"""
1. Inheritance
"""

# class Server: #parent
#     def __init__(self, name):
#         self.name = name

#     def show_count(self, count):
#         print(f"server count: {count}")

# class WebServer(Server):      #child
#     def __init__(self, name):
#         self.name = name

# web1 = WebServer("Flipkart")
# print(web1.show_count(3))


"""
super()
"""

# class Server:
#     def __init__(self, name):
#         self.name = name

# class WebServe(Server):
#     def __init__(self, name, website):
#         super().__init__(name)
#         self.website = website

# web1 = WebServe("web-1", "sample.com")
# print(web1.name)



"""
Encapsulation
"""


#public

# class Server:
#     def __init__(self, name):
#         self.name = name   #public     

#     def show_name(self):       #public
#         print(self.name)


#public: class, function, globally
#protected: child class
#private: 


# class Server:
#     def __init__(self, name):
#         self._environment = name

#     def _show_name(self):
#         print(self._environment)


# server1 = Server("web-1")
# print(server1._environment)



class Server:
    def __init__(self, name):
        self.__password = "example"

    def __show_password(self):
        print(self.__password)


"""
abstraction
"""

from abc import ABC, abstractmethod

class Deployement(ABC):
    @abstractmethod
    def deploy(self):
        pass

class WebDeployement(Deployement):
    def deploy(self):
        print("deploying")


dp = WebDeployement()
dp.deploy()



"""
Polymorphism
"""

class WebServer:
    def start(self):
        print("Starting web server..")

class DataBaseServer:
    def start(self):
        print("Starting DB...")



def start(a, b):    #ob1
    pass

def start(a, b,c):  #ob2
    pass
    