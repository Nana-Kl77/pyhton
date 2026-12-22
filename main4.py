# opperators and conditions

# miniwebis operatorebi
from ast import If


x=5
x=x+6
x+=6
# print(x)

x*=2
x/=3
x//=3

# logikuri operatorebi (and, or, not)
a=True
b=False
and1=a and b
or1=a or b
not1=not a
and2=a and not b
and3=not a and b
# print(and1)
# print(or1)
# print(not1)
# print(and2)
# print(and3)

# print(True and False and False and True and False)
# print(True or False or False or True or False)
# print(True or False and True and False or True and True or False)
# ands aqvs upiratesoba

# print(4 or 8)
# print(4 and 8)
# print(0 and 8)

# print(5 or "test" or None or 3.14 or False)
# print(5 and "test" and None and 3.14 and False)


# shedarebis operatorebi
# a=6
# b=7
# print(a>b)
# print(a<b)
# print(a>=b)
# print(a<=b)
# print(a==b)
# print(a!=b)

x=19
y=23
# print(x < 15 < y)
name1="bruh"
name2="bruh"
# print(name1 == name2)

# print('h'>'k')
# print('hello'<'HELLO WORLD')

# print(ord('h'))



# identurobis operatori

a=int("508")
b=int("508")

# print(id(a))
# print(id(b))
# print(a==b)
# print(a is b)


a=[8]
b=[8]
# print(a is b)
# print(a==b)




# pirobiti operatori (if, elif, else)

a=8
b=7
# if a>b:
#     print('a is greater than b')
# else:
#     print('a is not greater than b')

number=100
# if number%2==0:
#     print("number is even")

# if number > 100:
#     print("number is greater than 100")
# elif number>50:
#     print("number is greater than 50")
# elif number>25:
#     print("number is greater than 25")
# else: print('number is less or equal to 25')


# username="admin"
# password="admin123"
# phone=123456
# user_username=input('enter username: ')


# if user_username==username:
#     user_password=input('enter password: ')
#     if user_password==password:
#         phone_number=int(input("enter ur phone number: "))
#         if phone_number==phone:
#             print('succesful')
#         else: print('wrong phone')
#     else: print('password false')
# else: print('login faield inccorect username')

a=3.14159265358979323846264338327950288419716939937510

match a:
    case 1:
        print('a is 1')
    case 2:
        print('a is 2')
    case _:
        print('undetected')