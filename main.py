weight = float(input("enter your weight:"))
unit = input("enter your unit choice (k/l):")
if unit == "k":
    weight = weight * 2.205
    unit = "lbs"
elif unit == "l":
    weight = weight / 2.205
    unit = "kgs"
     print(f"your weight is: {weight}{unit}")
else:
     print(f"your{unit} is out of order")