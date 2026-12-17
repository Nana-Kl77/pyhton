a=float(input('sheiyvanet ricxvi:  '))
b=float(input('sheiyvanet meore ricxvi:  '))
c=float(input('sheiyvanet mesame ricxvi:  '))


if a==b :
    print(f'pirveli da meore ricxvebi ertnairia.')
elif a==c:
    print(f'pirveli da mesame ricxvebi ertnairia.')
elif b==c:
    print(f'meore da mesame ricxvebi ertnairia.')
else:
    if a>b and a>c:
        biggest=a
    elif b>a and b>c:
        biggest=b
    else:
        biggest=c

    if biggest==int(biggest):
       biggest=int(biggest)
    print(f"yvelaze didi ricxvia {biggest}")