total=0
count=0
lst=[2, 5, 43245, 4, 67]
for num in lst:
    # print(num) 
    total+=num
    count+=1
avg=total/count
print(f"total is {total}. average is {avg}.") 