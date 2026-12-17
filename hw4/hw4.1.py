weight=float(input('enter weight in kilograms:  '))
height=float(input('enter height in centimeters:  '))

height1=height/100
bmi=round(weight/height1**2, 2)


if bmi<19: 
    print(f"you are underweight and your bmi is {bmi}")
elif 19<=bmi<=25: 
    print(f"you are normalweight and your bmi is {bmi}")
else: 
    print(f"you are overweight and your bmi is {bmi}")