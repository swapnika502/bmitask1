# bmi.py

def calculate_bmi(weight, height):
    """
    weight in kilograms
    height in meters
    """
    bmi = weight / (height ** 2)
    return bmi

def bmi_category(bmi):
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 24.9:
        return "Normal weight"
    elif 25 <= bmi < 29.9:
        return "Overweight"
    else:
        return "Obese"

if __name__ == "__main__":
    print("=== BMI Calculator ===")
    try:
        weight = float(input("Enter your weight (kg): "))
        height = float(input("Enter your height (meters): "))
        
        bmi = calculate_bmi(weight, height)
        category = bmi_category(bmi)

        print(f"\nYour BMI: {bmi:.2f}")
        print(f"Category: {category}")
    except ValueError:
        print("Please enter valid numbers for weight and height.")
