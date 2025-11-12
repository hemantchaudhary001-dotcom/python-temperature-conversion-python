# program to convert temperature between Celsius and Fahrenheit

temp = input("Enter temperature (e.g., 32F, 100C): ")
if temp[-1].upper() == "F":
    celsius = (float(temp[:-1]) - 32) * 5/9
    print(f"Temperature in Celsius: {round(celsius, 2)} C")
elif temp[-1].upper() == "C":
    fahrenheit = (float(temp[:-1]) * 9/5) + 32
    print(f"Temperature in Fahrenheit: {round(fahrenheit, 2)} F")
else:
    print("Invalid input temperature unit.")



