# i=0
# if i<10:
#     print("hello")
#
# print("Hi")
#
# j=0
# while j<10:
#     print("hello",j)
#     j=j+1
#
# print("Hi")

# a=int(input("enter upper limit"))
# b=int(input("enter lower limit"))
#
# while a>=b:
#     if a % 2 ==0:
#       print(a)
#     a=a-1
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    a, b = b, a

a = a + 1

while a < b:
    if a % 2 == 0:
        print(a)
    a = a + 1

