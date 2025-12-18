# a simple weight converter

weight = float(input("Enter your weight: ")) 
unit = input("Kilograms or Pounds? (K or L): ").upper()

if unit == "K":
  weight = weight * 2.205
  unit = "Lbs"

elif unit == "L":
  weight = weight / 2.205
  unit = "Kgs"

else:
  print(f"{unit} is not valid")
  exit()

print(f"Your weight is: {round(weight,2)} {unit}")