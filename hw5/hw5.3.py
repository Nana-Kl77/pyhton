price=50
while price>0:
    tanxa=int(input(f'gadasaxdeli safasuri aris {price}. sheiyvanet kupiura(5, 10, 20):  '))
    if tanxa not in(20, 10, 5):
        print('kupiura ar aris validuri')
    else:
        price=price-tanxa
if(price<=0):
    xurda=-price
    print(f'gadaxdilia. xurda - {xurda}')