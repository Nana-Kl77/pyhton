import random
lst=[random.randint(-50, 50) for num in range(20)]
lst1=[i for i in lst if i%2==0]
print(lst)
print(lst1)
