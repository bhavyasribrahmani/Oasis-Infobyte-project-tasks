from datetime import datetime

print("=" * 60)
print("        BMI (Body Mass Index) Calculator")
print("=" * 60)

print("\nWhat is BMI?")
print("BMI (Body Mass Index) is a measure that uses your")
print("height and weight to estimate whether your weight")
print("is in a healthy range.\n")

try:
    name = input("Enter your name: ").strip()

    print("\nPlease provide the following details:")
    weight = float(input("Enter your weight (in kilograms): "))
    height = float(input("Enter your height (in meters): "))

    if weight <= 0 or height <= 0:
        print("\nError: Weight and height must be greater than zero.")

    else:
        bmi = weight / (height ** 2)

        if bmi < 18.5:
            category = "Underweight"
            suggestion = (
                "You may need to increase your calorie intake and "
                "consult a healthcare professional if necessary."
            )

        elif bmi < 25:
            category = "Normal Weight"
            suggestion = (
                "Great job! Maintain your healthy lifestyle through "
                "balanced nutrition and regular exercise."
            )

        elif bmi < 30:
            category = "Overweight"
            suggestion = (
                "Consider increasing physical activity and adopting "
                "a balanced diet to improve your health."
            )

        else:
            category = "Obese"
            suggestion = (
                "It is recommended to consult a healthcare professional "
                "for guidance on achieving a healthier weight."
            )

        print("\n" + "=" * 60)
        print("BMI ANALYSIS REPORT")
        print("=" * 60)

        print(f"Name                : {name}")
        print(f"Date                : {datetime.now().strftime('%d-%m-%Y')}")
        print(f"Weight              : {weight} kg")
        print(f"Height              : {height} m")
        print(f"BMI Value           : {bmi:.2f}")
        print(f"BMI Category        : {category}")

        print("\nHealth Recommendation:")
        print(suggestion)

        print("\nBMI Category Reference:")
        print("Underweight : BMI < 18.5")
        print("Normal      : BMI 18.5 - 24.9")
        print("Overweight  : BMI 25.0 - 29.9")
        print("Obese       : BMI >= 30")

        print("\nThank you for using the BMI Calculator!")
        print("=" * 60)

except ValueError:
    print("\nInvalid input detected.")
    print("Please enter numeric values for weight and height.")