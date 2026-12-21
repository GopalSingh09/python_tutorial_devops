# # # # a = 10  #001-obj
# # # # b = a   #001-obj->a

# # # # import copy

# # # # #shallow or deepcopy

# # # # original_list = [[1,2], [3,4], [5,6]]
# # # # # shallow_list = copy.copy(original_list)

# # # # obj1 = ""
# # # # """
# # # # original_list
# # # # [ELEMENTS]->001
# # # # [1,2, 100]->002
# # # # [3,4]->003
# # # # [5,6]->004

# # # # shallow_list:
# # # # [ELEMENT]->002
# # # # [1,2, 100]->002
# # # # [3,4]->003
# # # # [5,6]->004


# # # # """



# # # # # print(original_list is shallow_list)
# # # # # print(original_list[0] is shallow_list[0])
# # # # # shallow_list[0].append(100)

# # # # # print(original_list)
# # # # # print(shallow_list)


# # # # original_list = [[1,2], [3,4], [5,6]]
# # # # deep_copy_list = copy.deepcopy(original_list)
# # # # """
# # # # original_list
# # # # [ELEMENTS]->001
# # # # [1,2]->002
# # # # [3,4]->003
# # # # [5,6]->004

# # # # shallow_list:
# # # # [ELEMENT]->010
# # # # [1,2]->011
# # # # [3,4]->003->012
# # # # [5,6]->004->013


# # # # """

# # # # # print(original_list is deep_copy_list)
# # # # # print(original_list[0] is deep_copy_list[0])
# # # # # deep_copy_list[0].append(100)

# # # # # print(original_list)
# # # # # print(deep_copy_list)



# # # # """
# # # # Mutable default
# # # # """


# # # # # def add_items(item, items=None):  #->None
# # # # #     if items is None:
# # # # #         items= []
# # # # #     items.append(item)
# # # # #     return items


# # # # # #dev1
# # # # # print(add_items("apple")) #["apple"]

# # # # # #dev2
# # # # # print(add_items("banana"))#["banana"]
# # # # # print(add_items("cherry"))#["cherry"]





# # # # """
# # # # *args: positional
# # # # **kwargs: dict: key-value

# # # # (a, b)
# # # # (a =  10)
# # # # """

# # # # def add(*args):     
# # # #     print(args) #(10,20,30,40)
# # # #     print(type(args))   #type-> tuple
# # # #     return sum(args)    #100

# # # # print(add(10,20,30,40))


# # # # def show(*items):
# # # #     print(items)

# # # # print(show(1,2,3,4,5))



# # # # #**kwargs

# # # # def show_user(**kwargs):
# # # #     print(kwargs)
# # # #     print(type(kwargs))

# # # # show_user(name="alex", role="dev", experience=2)


# # # # # def func(a, b):
# # # # #     a.get("a", None)
# # # # #     pass

# # # # # func(1, 2)  #*args->tuple
# # # # # func(a=1, b=2)  #**kwargs->dict


# # # # # def create_user(user_id:int, *role, **details):
# # # # #     print(user_id)
# # # # #     print(role)
# # # # #     print(details)

# # # # # create_user(
# # # # #     101,        #normal
# # # # #     "developer",#*->tuple
# # # # #     "admin",    #*->tuple
# # # # #     name="alex",    #**->k:v
# # # # #     active="True"   #**->k:v
# # # # # )



# # # # #unpacking arguments * and **

# # # # def add(a, b, c):   #def->unpack->para=para[0] = a, para[1]=b, para[2] = c
# # # #     return a + b + c


# # # # number = [1,2,3]

# # # # print(add(*number))


# # # # def create_profile(name, city):
# # # #     print(name)
# # # #     print(city)


# # # # profile = {
# # # #     "name":"Alex",
# # # #     "city":"Delhi"
# # # # }

# # # # create_profile(**profile)




# # # # #keyword only arguments->*


# # # # #(normal, True)
# # # # # def create_account(user_id, *, is_admin=False):
# # # # #     print(user_id)
# # # # #     print(is_admin)

# # # # # create_account(101, True)



# # # """
# # # Local - Global

# # # Enclosing
# # # def func1():
# # #     var = 1
# # #     def func2():
# # #         var
# # # """


# # # def outer():
# # #     message= "hello from outer"

# # #     def inner():
# # #         print(message)

# # #     inner()

# # # outer()



# # # count = 0

# # # def called():
# # #     global count
# # #     count+=1

# # # called()
# # # called()

# # # called()

# # # print(count)


# # # def outer(name):
# # #     message= "hello from outer"

# # #     def inner():
# # #         nonlocal message
# # #         message = "bye bye"
# # #         return message

# # #     return inner

# # # t = outer("name")#->inner
# # # print(t())

# # # #memory
# # # #count = 1

# # # def counter():
# # #     count = 0   

# # #     def increase():
# # #         nonlocal count
# # #         count+=1
# # #         return count

# # #     return increase

# # # counter_obj = counter() #increase->obj1

# # # print(counter_obj())    #   obj1->count=1
# # # print(counter_obj())    #   obj1->1->2
# # # print(counter_obj())    #   obj1->2->3




# # # #closure 


# # # def make_multiplier(factor):    #2, 3,4

# # #     def multiply(number):
# # #         return number * factor

# # #     return multiply

# # # double = make_multiplier(2)#->multiply obj-> factor =2      (number * 2)
# # # triple = make_multiplier(3)#->multiply obj2-> factor =3      (number * 3)

# # # print(double(5))    #(5 * 2)
# # # print(triple(5))    #(5 * 3)



# # # """
# # # Late binding
# # # """

# # # #lambda paramter/return : function definition


# # # # functions = []
# # # #     #0, 3: 012
# # # # for i in range(3):  #0,1,2
# # # #     functions.append(lambda:i)
# # # # """
# # # # run = 1: i = 0
# # # # run = 2: i = 1
# # # # run = 3: i = 2 -> end-> memory 
# # # # """
# # # ##[func1[i], func2[i], func3[i]]
# # # # # [lambda 0, 1, 2]->[func1(0), func2(1), func3(2)]-> [0,1,2]

# # # # #[func1(i) func2[i]  func3[i]] -> i = 2


# # # # print([fn() for fn in functions])   #2 2 2



# # # functions= []

# # # for i in range(3):
# # #     functions.append(lambda i=i: i)     #[func[i=0], func[i=1], func[i=2]]

# # # """
# # # def func(i):
# # #     return i
# # # """

# # # print([fn() for fn in functions])       #[0, 1, 2]

# # # #list comprehension:

# # # # squares = []
# # # # for number in range(1,5):
# # # #     squares.append(number * number)

# # # # print(squares)


# # # # squares = [number * number for number in range(1,5)]
# # # # print(squares)


# # # #dictionary comprehension


# # # # squares = {number : number * number for number in range(1,5)}
# # # # print(squares)

# # # #set comprehension

# # # # numbers = [1,2,2,3,3,4, 4,5]

# # # # unique_squares = {number * number for number in numbers}

# # # # print(unique_squares)



# # # #Generator expression
# # # print("-------------------------------------------")
# # # squares = (number * number for number in range(1,6))    #[1,2,3,4,5]-> 1, 2, 3
# # # #(1,4,9,16,25) #5- memory addr 

# # # print(next(squares))
# # # print(next(squares))
# # # print(next(squares))


# # # """
# # # collections

# # # 1. deque
# # # """

# # # from collections import deque


# # # queue = deque()

# # # queue.append("task1")
# # # queue.append("task2")
# # # #[task1, task2]

# # # queue.popleft()



# # # """
# # # Counter
# # # """


# # # # from collections import Counter

# # # # letters = ["a", "b", "c", "d", "a", "c", "a", "b"]

# # # # counts = Counter(letters)

# # # # print(counts)
# # # # print(counts["a"])
# # # # print(counts.most_common(2)) #[a: n, b : m, c: i]



# # # from collections import defaultdict

# # # groups = defaultdict(list)

# # # groups["developer"].append("Alex")
# # # print(groups)
# # # #{"developer":[]}



# # # """
# # # __iter__(): iterator obj
# # # __next__(): next return
# # # """


# # # numbers = [1,2,3]

# # # iterator = iter(numbers)

# # # print(next(iterator))
# # # print(next(iterator))


# # """
# # Custom Iterator
# # """


# # class CountDown:
# #     def __init__(self, start):
# #         self.current = start

# #     def __iter__(self):
# #         return self

# #     def __next__(self):
# #         if self.current < 0:
# #             raise StopIteration

# #         value = self.current
# #         self.current -= 1
# #         return value


# # #3-> 2-> 1->stop

# # #next(number)
# # for number in CountDown(3):
# #     print(number)


# """
# yield: function state-> pause
# """


# # def numbers():
# #     yield 1     #pause 
# #     print("pause")
# #     yield 2     #pause
# #     print("pause")
# #     yield 3
# #     print("pause")
# #     yield 100


# # for number in numbers():
# #     print(number)


# squares = (number * number for number in range(1_000_000))  
# print(next(squares))
# print(next(squares))

class InsufficientBalance(Exception):
    pass

def withdraw(balance, amount):
    if amount> balance:
        raise InsufficientBalance("No enough balance")
    return balance - amount

print(withdraw(100, 200))
