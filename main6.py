# lists
# empty_list=[]
# print(empty_list)
# print(type(empty_list))
# print(len(empty_list))

# elist=list()
# print(elist)

# int_list=[1,2,3,4,5]
# lst= list("test")
# print(lst)

# print(mixed_list[-1][2])
# print(mixed_list[1:4])
# mixed_list[0]=2
# print(mixed_list)

# for i in mixed_list:
#     print(i)
# for i in range(len(mixed_list)):
#     print(f"index: {i}, item: {mixed_list[i]}")


# mixed_list.append(5)
# boloshi amatebs
# mixed_list.insert(1, "bruh")
# mixed_list.pop(0)
# mixed_list.remove("alex")
# mixed_list.sort(reverse=True)
# mixed_list.reverse()
# print(mixed_list.index(True,2))
mixed_list=[1, 'alex', None, True, 3.14, [1,2,3]]
# mixed_list.extend([5,8])
# print(mixed_list)


# lst1=[1,2,3]
# lst2=lst1.copy()

# lst=[]
# for i in range(1,21):
#     lst.append(i)
# print(lst)
# lst = ["hello world" for i in range(1,21)]
# print(lst)
names=['john', 'alex', 'otar', 'nina', 'ana', 'ia']
# lst=[]
# for name in names:
#     lst.append(name.title())

new_names=[name.capitalize() for name in names if len(name)>3]
print(new_names)