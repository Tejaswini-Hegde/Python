""" name=input("Enter your name: ")
print("Hello!,",name,"How are you!")
print(f"name is {name}, How are you!")

x,y = input("Enter two numbers : ").split()
x=int(x)
y=int(y)



print("Sum is :",x+y) """

""" name = "Alex"
age = 0

if name == "Alex" or name == "John" and age >= 2:
    print("Hello! Welcome.")
else:
    print("Good Bye!!")

" """

## Looping Statements
""" cnt=0
while cnt<3:
    print("Hey There!")
    cnt+=1

##List comprehension
a=[]
for i in range(3):
    a.append(i**3)
print(a)
squares = [x**2 for x in range(10)]
print(squares)
 """

""" def f1():
    s = 'I love GeeksforGeeks'
    def f2():
        print(s)
    f2()
f1()
 """

""" def greet(name):
    #print(f"Hello {name}, Welcome to GeeksforGeeks")
    return "{}!.. Welcome to Geeks For Geeks".format(name)

print(greet("Teju")) """


def myFunc(*args,**kwargs):
    print("Positional arguments are :",args)
    print("Keyword arguments are :",kwargs)
myFunc(1,2,3,a=4,b=5)

course=["science","maths"]
name={"s1":"Sham","s2":"Ram"}
myFunc(course,name)
myFunc(*course,**name)