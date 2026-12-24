import random
num=random.randint(1,100)
# print(num)
lives=5


while lives>0:
    guess=int(input('sheiyvanet mteli ricxvi 1-100:  '))
    if guess!=num:
        lives-=1
        if guess<num: shedareba="metia"
        elif guess>num: shedareba="naklebia"
        if lives>0: 
            print(f"gamosacnobi ricxvi {shedareba} {guess}-ze. dagrchat {lives} sicocxle")
    else: 
        print('you won')
        break
else: print('you lost')