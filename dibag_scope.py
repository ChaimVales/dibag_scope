#1
def greet(username):
    return f"Hello, {username}!"
username ="moshe"
print(greet(username))

#2
counts = {"a":1, "b":2, "c":3}
counts2 = {"a":1, "b":2, "c":3}
for k in counts:
    if counts[k] % 2 == 1:
        del counts2[k]           
print(counts2)

#3
text = "debugging"
print(text +"!")

#4
nums = [1, 2, 3]
for i in range(0, len(nums)):
    print(nums[i]+1)

#5
config = {"host": "localhost", "port": 5432,"username":"moshe"}
print(config["username"])

#6
age = 12
print(age + 5)

#7
user_input = "12.5"
print(float(user_input))

#8
def ratio(a, b):
    return a / b
print(ratio(10, 1))

#9
import json
print(json.dumps({"ok": True}))

#10
def down(n):
    if n <=0:
        return 0
    return down(n - 1)
print(down(5))

#11 ?
x = 5
while x > 0:
    print(x)
    x -= 1

# 12 
def add_item(item, bucket=[]):
    bucket.append(item)
    return bucket
print(add_item("a",[]))
print(add_item("b",[]))


#1
#בגלל שהפונקציה לא מזהה את המשתנה בחוץ
x = 10

def show():
    global x 
    x = 5
    print("Inside:", x)

show()
print("Outside:", x)

#2
#בגלל שאין הצהרה על גלובל
count = 0

def add():
    global count
    count += 1
    print(count)

add()

#3
#
# def outer():
#     msg = "Hello"
#     def inner():
#         print(msg)
        
#     inner()

# outer()

#4
#בגלל שזה בפונקציה בתוך פונקציה ולא בראשי
def counter():
    num = 0
    def add_one():
        nonlocal num
        num += 1
        print(num)
    add_one()

counter()

#5
#
name = "Tom"

def greet():
    global name
    name = "Ben"
print("Hi", name)

greet()
print("Bye", name)






