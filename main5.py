# ciklebi iteracia (mxolod stringi aris iterirebadi)

# while loop

# print('hello world')
# while True:
#     print('bruh')
 
# print('bye')


# a=0
# b=10
# while a<b:
#     print(a)
#     a+=1
# else:
#     print('blockkk')


# counter = 0
# while counter<5:
#     counter+=1
#     print('hello world') 

# counter = 5
# while counter:
#     print('hello world')
#     counter-=1



# while True:
#     print('hello world')
#     break
# else: print('hofiw')

# password="python"
# user_password=input('enter password..  ').lower()

# while True:
#     if user_password==password:
#         print('succes')
#         break
#     else:print('invalid')


# password="python"
# tries=3

# while tries>0:
#     user_password=input('enter password..  ').lower().strip()
    
#     if user_password==password:
#             print('succes')
#             break
#     else:
#             tries-=1
#             print(f'invalid {tries} tries left')
# else:print('too many attempts')



# password="python"
# tries=3

# while tries>0:
#     user_password=input('enter password..  ').lower().strip()
    
#     if user_password==password:
#         print('succes')
#         break
#     if user_password=="":
#         print(f"no empty password. {tries} tries left")
#         continue
#     tries-=1
#     print(f'invalid {tries} tries left')
# else:print('too many attempts')



# for loop
# name='me'
# for char in name:
#     print(char)
# for char in name:
#     print('hello world')


# name='kartoffel'
# iterator=iter(name)
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))
# print(next(iterator))


# for i in range(1,6):
#     for j in range(1,6):
#         print(f'i={i}, j={j}')

import random
print(random.randint(1,10))
print(random.randrange(1,10))
print(random.random())
print(random.choice('bruh'))