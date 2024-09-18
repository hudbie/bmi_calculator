"""
User Interface Module
Handles user input and output for BMI calculator
"""

def get_user_input() -> tuple:
    """
    Get weight and height from user with validation
    
    Returns:
        Tuple of (weight, height)
    """
    while True:
        try:
            weight = float(input("Enter your weight in kilograms: "))
            height = float(input("Enter your height in meters: "))
            
            if weight <= 0 or height <= 0:
                print("Please enter positive values for weight and height.")
                continue
                
            return weight, height
            
        except ValueError:
            print("Please enter valid numbers for weight and height.")

def display_results(weight: float, height: float, bmi: float, category: str, recommendation: str):
    """
    Display BMI calculation results in a formatted way
    
    Args:
        weight: User's weight in kg
        height: User's height in m
        bmi: Calculated BMI value
        category: BMI category
        recommendation: Health recommendation
    """
    print("\n" + "="*50)
    print("BMI CALCULATION RESULTS")
    print("="*50)
    print(f"Weight: {weight} kg")
    print(f"Height: {height} m")
    print(f"BMI: {bmi}")
    print(f"Category: {category}")
    print(f"Recommendation: {recommendation}")
    print("="*50)