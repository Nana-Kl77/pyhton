res = None

a=float(input('sheiyvanet ricxvi:  '))
b=float(input('sheiyvanet ricxvi:  '))
opp=input('sheiyvanet aritmetikuli operatori:  ')

if opp=="+":
    res=a+b

elif opp=="-":
    res=a-b

elif opp=="*":
    res=a*b

elif opp=="/":
    res=a/b

elif opp=="//":
    res=a//b

elif opp=="%":
    res=a%b

elif opp=="**":
        res=a**b

else:
    print('unknown opperator')


if float(a)!=int(a):
    ar=a
else: ar=int(a)

if float(b)!=int(b):
    br=b
else: br=int(b)

if float(res)!=int(res):
        result=res
else: result=int(res)



print(f"{ar}{opp}{br}={result}")
