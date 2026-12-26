# mgoni cota problemebi aqvs :/
# davalebas asrulebs magram xandaxan iwedeba da sanam ctrl c-s ar viyeneb terminalshi ar mushaobs *-*

persons = [
    ['Kelly', 'Simpson', 26],
    ['Erika', 'Stephens', 24],
    ['Cheryl', 'Dunn', 30],
    ['Amy', 'Larsen', 49],
    ['Christine', 'Gordon', 23],
    ['Monica', 'Huff', 38],
    ['David', 'Nixon', 36],
    ['Cindy', 'Escobar', 41],
    ['Cindy', 'White', 33],
    ['Joel', 'Hall', 43],
    ['Steven', 'Winters', 28],
    ['Alex', 'Cole', 68],
    ['Alex', 'Smith', 32],
    ['Alex', 'White', 42],
    ['Brittany', 'Thompson', 18],
    ['Ernest', 'Young', 43],
    ['Traci', 'Wells', 38],
    ['Andrew', 'Flores', 61],
    ['Christopher', 'Lewis', 29],
    ['Kevin', 'Willis', 57],
    ['Kayla', 'Lucas', 28],
    ['Michelle', 'Rush', 43],
    ['Thomas', 'Mason', 37]
]
while True:
    stop=False
    matched_person=None
    names=[]

    name=input('enter name:  ').lower().strip()
    if name=='stop': 
        break

    for i in persons:
        if name==i[0].lower():
            names.append(i[1].lower())
  
    if len(names)==0:
        print('person not found')
        continue
    
    ln=input('enter last name:  ').lower().strip()
    if ln=='stop': 
        break

    for i in persons:
        if  name==i[0].lower() and ln==i[1].lower():
            matched_person=i
            print(f'your age is {i[2]}.')
            break

    if matched_person is None:
        print('person not found')   