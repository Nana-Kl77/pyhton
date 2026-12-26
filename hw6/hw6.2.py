lst=['a', 'b', 2, 4, 2, 'c', 'j', 1, 'b', 'd', 'c', 4, 1]
uni=[]
for i in lst:
    if i not in uni:
        uni.append(i)
print(uni)