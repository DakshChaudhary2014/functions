def add(p,q):
    return p+q
def sub(p,q):
    return p - q
def mul(p,q):
    return p * q
def div(p,q):
    return p/q

print("please select the operation")
print("a. add")
print("b. subtract")
print("c. multiply")
print("d. divide")

choice = input("please enter your choice a/b/c/d ")

num1 = int(input("please the first no."))
num2 = int(input("please enter the second no."))

if choice == "a":
    print(num1 , "and",num2,"=",add(num1,num2))
elif choice == "b":
    print(num1 , "and",num2,"=",sub(num1,num2))
elif choice == "c":
    print(num1 , "and",num2,"=",mul(num1,num2))
elif choice == "d":
    print(num1 , "and",num2,"=",div(num1,num2))

else:
    print("invalid input")



