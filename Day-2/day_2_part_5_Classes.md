# Part 5: Classes and Object-Oriented Programming (OOP)

## 1. What Is Object-Oriented Programming?

Object-Oriented Programming, commonly called **OOP**, is a way of organising code around objects.

An object combines:

- **Data:** Information about something.
- **Behaviour:** Actions that something can perform.

For example, a server has data such as its name, environment, and status. It can also have behaviours such as starting, stopping, or displaying its status.

Python supports OOP through classes and objects.

OOP becomes useful when a program grows and needs to represent many similar things in an organised way.

## 2. What Is a Class?

A class is a blueprint or template used to create objects.

Think of a class as a design for a server record. The class describes what information each server object can store and what actions it can perform.

Example:

```python
class Server:
    pass
```

Here:

- `class` is the keyword used to define a class.
- `Server` is the class name.
- `pass` is a placeholder that means no code is defined inside it yet.

By convention, Python class names use `PascalCase`, where each word begins with a capital letter.

Examples:

- `Server`
- `CloudResource`
- `DeploymentManager`


## Why we needed classes?
We needed classes in Python OOP to group related data and actions together under one reusable blueprint so big programs don't turn into scattered variables and messy functions.
Think of a class like a house plan or cookie cutter: it describes what something has (attributes) and what it can do (methods), and every object you make from it gets its own copy.

• Keeps data and actions in one place: Instead of passing balance, owner, and account_type into separate functions all over your code, a BankAccount class holds them together.

• Avoids copy-paste mistakes: Once you define the blueprint once, creating 500 users or game characters is clean and consistent.

• Protects and organizes rules: You can control how data gets updated (encapsulation) and hide messy inner details (abstraction).

• Lets you build on existing work: A specialized class (like SavingsAccount) can reuse what a general class already does and tweak only what's different (inheritance and polymorphism).

##why classes when we have functions?
Functions are great for reusing an action, while classes are needed to manage state (memory) and tie that memory directly to its actions.
A regular function does its job and immediately forgets everything once it finishes. If you have 100 players in a game or 500 bank accounts, functions alone force you to manually track everyone's data and pass it around constantly.

Where Functions Alone Fall Short

• Functions have no memory: Every time you call add_money(balance, 50), you have to hand it the current balance and save the new result yourself. A class object remembers its own balance automatically (rahul_account.add_money(50)).
• Data gets scattered: With only functions, you end up juggling messy parallel lists or dictionaries (player1_hp, player2_hp, player1_score, player2_score) and passing 5 or 6 arguments into every function.
• No protection for your data: With plain functions and dictionaries, any part of your code can accidentally overwrite account["balance"] = -9999. A class lets you guard that data so only approved methods can change it.
• Harder to create variations: If you need a normal User and an AdminUser that behaves mostly the same with two extra powers, functions force you into messy if user_type == "admin": checks everywhere. Classes let AdminUser inherit everything from User cleanly.

Quick Rule of Thumb

• Use functions when you take an input, process it, and return an output (like calculate_tax(amount)).
• Use classes when you have "things" in your program that have properties that change over time and actions tied to those properties.
If you share a small piece of code you are working on (or a project idea), I can show you whether functions alone are enough or how a class would simplify it.


## 3. What Is an Object?

An object is an instance of a class.

If a class is the blueprint, an object is something created using that blueprint.

```python
class Server:
    pass

server1 = Server()
server2 = Server()
```

Here:

- `Server` is the class.
- `server1` is an object of the `Server` class.
- `server2` is another object of the same class.

Both objects come from the same class, but they are separate objects.

You can check their type:

```python
print(type(server1))
```

Output:

```text
<class '__main__.Server'>
```

The exact module name shown may differ depending on where the class is defined.

## 4. Adding Data to a Class: Attributes

Attributes are variables that store information associated with an object or a class.

A simple class can store server details:

```python
class Server:
    pass

server1 = Server()

server1.name = "web-01"
server1.environment = "production"
server1.status = "running"

print(server1.name)
print(server1.environment)
print(server1.status)
```

Output:

```text
web-01
production
running
```

The attributes are:

- `name`
- `environment`
- `status`

This example adds attributes after creating the object. A more organised approach is to initialise the attributes when the object is created.

## 5. The `__init__()` Method

`__init__()` is a special method that Python calls when a new object is created.

It is commonly used to initialise an object's attributes.

```python
class Server:
    def __init__(self, name, environment):
        self.name = name
        self.environment = environment

server1 = Server("web-01", "production")

print(server1.name)
print(server1.environment)
```

Output:

```text
web-01
production
```

Explanation:

- `def __init__(...)` defines the initialisation method.
- `self` refers to the current object.
- `name` and `environment` are parameters.
- `self.name` and `self.environment` create attributes on that object.
- `Server("web-01", "production")` creates an object and provides the values.

You normally do not call `__init__()` directly. Python calls it when you create an object.

## 6. Understanding `self`

`self` refers to the current object.

It allows a method to access or update the attributes belonging to that particular object.

```python
class Server:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print("Server name:", self.name)

server1 = Server("web-01")
server2 = Server("db-01")

server1.show_name()
server2.show_name()
```

Output:

```text
Server name: web-01
Server name: db-01
```

The same method works with different objects. `self` refers to whichever object called the method.

When you call `server1.show_name()`, Python passes `server1` as the first argument automatically.

## 7. Methods: Functions Inside a Class

A function defined inside a class is called a **method**.

Methods describe actions that an object can perform.

```python
class Server:
    def __init__(self, name, status):
        self.name = name
        self.status = status

    def show_status(self):
        print(self.name, "is", self.status)

server1 = Server("web-01", "running")

server1.show_status()
```

Output:

```text
web-01 is running
```

Here, `show_status()` is a method.

### 7.1 Updating an object's data using a method

```python
class Server:
    def __init__(self, name, status):
        self.name = name
        self.status = status

    def stop(self):
        self.status = "stopped"

server1 = Server("web-01", "running")

server1.stop()

print(server1.status)
```

Output:

```text
stopped
```

The `stop()` method updates the status attribute of the object.

This example changes data in Python only. It does not actually stop a real operating system service or server.

## 8. Types of Classes and Methods

For beginner-level Python, it is useful to understand the difference between built-in classes and classes that we create ourselves.

### 8.1 Built-in classes

Python provides built-in types such as:

- `int`
- `str`
- `list`
- `dict`
- `tuple`
- `set`

These are classes provided by Python.

```python
name = "web-01"
servers = ["web-01", "db-01"]

print(type(name))
print(type(servers))
```

Output:

```text
<class 'str'>
<class 'list'>
```

### 8.2 User-defined classes

A user-defined class is a class that you create in your own program.

```python
class Server:
    pass

server1 = Server()

print(type(server1))
```

Output:

```text
<class '__main__.Server'>
```

### 8.3 Instance methods

An instance method works with a particular object. It receives `self` as its first parameter.

```python
class Server:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print(self.name)

server1 = Server("web-01")
server1.show_name()
```

### 8.4 Class methods

A class method works with the class itself rather than a particular object's data. It uses the `@classmethod` decorator and receives `cls` as its first parameter.

```python
class Server:
    platform = "Linux"

    @classmethod
    def show_platform(cls):
        print(cls.platform)

Server.show_platform()
```

Output:

```text
Linux
```

`cls` refers to the class.

### 8.5 Static methods

A static method is a function placed inside a class because it is related to that class's purpose. It does not automatically receive `self` or `cls`.

It uses the `@staticmethod` decorator.

```python
class Server:
    @staticmethod
    def validate_name(name):
        return name.startswith("web-")

print(Server.validate_name("web-01"))
```

Output:

```text
True
```

For now, focus mainly on classes, objects, `__init__()`, attributes, and instance methods. Class methods and static methods are useful to recognise, but you do not need to use them in every program.

## 9. Class Members: Attributes and Methods

Class members are the variables and methods defined inside a class.

The main categories are:

1. Instance attributes
2. Class attributes
3. Instance methods
4. Class methods
5. Static methods

### 9.1 Instance attributes

Instance attributes belong to a particular object. They are usually created using `self`.

```python
class Server:
    def __init__(self, name, environment):
        self.name = name
        self.environment = environment

server1 = Server("web-01", "production")
server2 = Server("db-01", "development")

print(server1.environment)
print(server2.environment)
```

Output:

```text
production
development
```

Each object has its own values.

### 9.2 Class attributes

A class attribute belongs to the class and is shared as a common value by its instances, unless an instance overrides it with its own attribute.

```python
class Server:
    platform = "Linux"

    def __init__(self, name):
        self.name = name

server1 = Server("web-01")
server2 = Server("db-01")

print(server1.platform)
print(server2.platform)
print(Server.platform)
```

Output:

```text
Linux
Linux
Linux
```

Here:

- `platform` is a class attribute.
- `name` is an instance attribute.

Use class attributes for values that should be common to the class. Use instance attributes for values that can differ between objects.

## 10. The Four Main OOP Concepts

The four commonly taught principles of OOP are:

1. Inheritance
2. Encapsulation
3. Abstraction
4. Polymorphism

The next sections introduce the first three requested concepts and also explain polymorphism briefly.

## 11. Inheritance

Inheritance allows one class to reuse and extend the features of another class.

- The existing class is called the **parent class** or **base class**.
- The class that inherits from it is called the **child class** or **derived class**.

Example:

```python
class Server:
    def __init__(self, name):
        self.name = name

    def show_name(self):
        print("Server:", self.name)


class WebServer(Server):
    def host_website(self):
        print(self.name, "is hosting a website.")


web1 = WebServer("web-01")

web1.show_name()
web1.host_website()
```

Output:

```text
Server: web-01
web-01 is hosting a website.
```

Explanation:

- `Server` is the parent class.
- `WebServer` is the child class.
- `WebServer(Server)` means `WebServer` inherits from `Server`.
- The child class can use the parent's `show_name()` method.
- The child class can also define its own method, `host_website()`.

### 11.1 The `super()` function

Use `super()` to call a method from the parent class.

```python
class Server:
    def __init__(self, name):
        self.name = name


class WebServer(Server):
    def __init__(self, name, website):
        super().__init__(name)
        self.website = website


web1 = WebServer("web-01", "example.com")

print(web1.name)
print(web1.website)
```

Output:

```text
web-01
example.com
```

`super().__init__(name)` calls the parent class's initialisation method so that the inherited `name` attribute is set.

### When is inheritance useful?

Inheritance is useful when multiple classes share common features.

For example, different infrastructure resource classes may share common information such as a name or region, while each resource type has its own additional behaviour.

## 12. Encapsulation

Encapsulation means keeping data and the methods that work with that data together inside a class.

It also involves controlling how an object's internal data is accessed or changed.

For example, a server object may provide a method to update its status rather than expecting every part of a program to change the status directly.

```python
class Server:
    def __init__(self, name):
        self.name = name
        self.__status = "stopped"

    def start(self):
        self.__status = "running"

    def show_status(self):
        print(self.__status)


server1 = Server("web-01")

server1.start()
server1.show_status()
```

Output:

```text
running
```

Here, `__status` uses a double underscore. Python applies name mangling to this attribute, making accidental direct access harder.

Python does not provide strict private access control like some other languages. Encapsulation is mainly about designing a clear interface for using an object's data.

### When is encapsulation useful?

It helps keep an object's internal state organised and encourages other parts of the program to use methods that control how the data changes.

## 13. Public, Protected, and Private Members

Python uses naming conventions to communicate how class attributes and methods are intended to be accessed.

### 13.1 Public members

A public member has no leading underscore.

It can be accessed from inside or outside the class.

```python
class Server:
    def __init__(self, name):
        self.name = name

server1 = Server("web-01")

print(server1.name)
```

Output:

```text
web-01
```

`name` is public.

### 13.2 Protected members

A protected member begins with a single underscore `_`.

This is a convention that tells other developers that the member is intended for internal use or use by subclasses.

```python
class Server:
    def __init__(self, name):
        self._environment = "production"

server1 = Server("web-01")

print(server1._environment)
```

This works in Python, but the leading underscore signals that the attribute should generally be treated as internal.

### 13.3 Private members

A private-style member begins with two leading underscores `__`.

Python applies name mangling to reduce accidental name conflicts and make direct access less convenient.

```python
class Server:
    def __init__(self, name):
        self.__password = "example"

server1 = Server("web-01")
```

Trying to access `server1.__password` normally raises an `AttributeError`.

The double underscore does not provide absolute security. It is not a way to store real passwords or secrets safely.

### Quick comparison

| Member style | Naming | Meaning |
|---|---|---|
| Public | `name` | Intended for normal access |
| Protected convention | `_name` | Intended for internal or subclass use |
| Private-style | `__name` | Name-mangled to reduce accidental access |

**Important:** These naming conventions are not a replacement for secure secret storage. Never hardcode real passwords, API keys, or cloud credentials in a class.

## 14. Abstraction

Abstraction means showing the user what they need to use while hiding unnecessary implementation details.

For example, when you call a method named `deploy()`, you may not need to know every internal step involved in deployment.

Python supports formal abstraction through the `abc` module.

```python
from abc import ABC, abstractmethod


class Deployment(ABC):

    @abstractmethod
    def deploy(self):
        pass


class WebDeployment(Deployment):

    def deploy(self):
        print("Deploying web application...")


deployment = WebDeployment()
deployment.deploy()
```

Output:

```text
Deploying web application...
```

Explanation:

- `ABC` is used to create an abstract base class.
- `@abstractmethod` marks a method that child classes must implement.
- `Deployment` describes the required action.
- `WebDeployment` provides the actual implementation.

You cannot normally create an object directly from `Deployment` while its abstract method remains unimplemented.

### When is abstraction useful?

Abstraction is useful when different types of objects should provide the same operation, even if each object performs that operation differently.

## 15. Polymorphism: One Interface, Different Behaviour

Polymorphism means that different objects can respond to the same method call in their own way.

Example:

```python
class WebServer:
    def start(self):
        print("Starting web server...")


class DatabaseServer:
    def start(self):
        print("Starting database server...")


servers = [WebServer(), DatabaseServer()]

for server in servers:
    server.start()
```

Output:

```text
Starting web server...
Starting database server...
```

Both objects have a `start()` method, but each performs a different action.

This makes it possible to write code that works with different object types through a common interface.

## 16. A Complete DevOps Example Using a Class

The following example brings together classes, objects, attributes, methods, and conditions.

```python
class Server:
    def __init__(self, name, environment, status):
        self.name = name
        self.environment = environment
        self.status = status

    def show_details(self):
        print("Server:", self.name)
        print("Environment:", self.environment)
        print("Status:", self.status)

    def start(self):
        self.status = "running"
        print(self.name, "has been started.")


server1 = Server("web-01", "production", "stopped")
server2 = Server("db-01", "production", "running")

server1.show_details()
server1.start()

print("Updated status:", server1.status)
```

Output:

```text
Server: web-01
Environment: production
Status: stopped
web-01 has been started.
Updated status: running
```

This is a model of server information in Python. The `start()` method only changes the object's status. It does not start an actual server.

## 17. Common Mistakes

- Forgetting to create an object using parentheses, such as `Server()`.
- Forgetting `self` as the first parameter of a normal instance method.
- Confusing a class with an object.
- Forgetting to use `self.attribute` when creating or accessing instance attributes.
- Forgetting to call the parent initialiser with `super()` when the child class needs it.
- Assuming `_name` or `__name` makes data completely secure.
- Expecting a model method to perform a real infrastructure operation when it only changes a Python variable.

## 18. Practice Exercises

### Exercise 1: Create a class

Create a class called `Server` and create two objects from it.

Print the type of each object using `type()`.

### Exercise 2: Add attributes

Create a `Server` class with an `__init__()` method.

Give each server:

- A name.
- An environment.
- A status.

Create two server objects with different values and print their attributes.

### Exercise 3: Add methods

Add a method called `show_details()` that prints the server's name, environment, and status.

Call the method on both objects.

### Exercise 4: Update server status

Add a method called `start()` that changes the object's status to `"running"`.

Create a server with the status `"stopped"`, call `start()`, and print the updated status.

### Exercise 5: Class attribute

Add a class attribute called `platform` with the value `"Linux"`.

Create two server objects and display the platform for both.

### Exercise 6: Inheritance

Create a parent class called `Server` with a `name` attribute.

Create a child class called `WebServer` that inherits from `Server` and adds a method called `host_website()`.

Create an object of `WebServer` and call both the inherited and child methods.

### Exercise 7: Public, protected, and private-style members

Create a class with:

- A public attribute called `name`.
- A protected-convention attribute called `_environment`.
- A private-style attribute called `__status`.

Print the public and protected attributes. Try accessing the private-style attribute directly and observe what happens.

### Exercise 8: Abstraction

Create an abstract class called `Deployment` with an abstract method called `deploy()`.

Create a child class called `WebDeployment` that implements the method.

Create an object and call `deploy()`.

## 19. Quick Recap

| Concept | Meaning |
|---|---|
| Class | A blueprint used to create objects |
| Object | An instance of a class |
| Attribute | Data associated with a class or object |
| Method | A function defined inside a class |
| `__init__()` | Initialises a newly created object |
| `self` | Refers to the current object |
| Inheritance | Allows a class to reuse and extend another class |
| Encapsulation | Keeps data and related behaviour together and controls how they are used |
| Abstraction | Hides implementation details behind a clear interface |
| Polymorphism | Allows different objects to respond to the same method call in different ways |
| Public | Normal member access |
| Protected convention | A single leading underscore |
| Private-style | Two leading underscores with name mangling |