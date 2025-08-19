weight = float(input("Enter your weight in kg: "))
height = float(input("Enter your height in meters: "))

while weight <= 0 or height <= 0:
    print("Weight and height must be positive numbers.")
    weight = float(input("Enter your weight in kg: "))
    height = float(input("Enter your height in meters: "))

bmi = weight / (height ** 2)

if bmi < 18.5:
    print("your BMI is %.2f, which is considered underweight.\n", bmi)
elif 18.5 <= bmi < 24.9:
    print("your BMI is %.2f, which is considered normal weight.\n", bmi)
elif 25 <= bmi < 29.9:
    print("your BMI is %.2f, which is considered overweight.\n", bmi)
else:
    print("your BMI is %.2f, which is considered obese.\n", bmi)