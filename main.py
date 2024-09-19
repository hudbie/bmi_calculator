"""
Main BMI Calculator Application
Provides user interface for BMI calculation
"""

from bmi_calculator import calculate_bmi, get_bmi_category, get_health_recommendation

def get_user_input() -> tuple:
    """
    Get weight and height input from user with validation
    
    Returns:
        Tuple of (weight, height)
    """
    print("=== BMI Calculator ===")
    print("Please enter your details:")
    
    while True:
        try:
            weight = float(input("Enter your weight in kilograms: "))
            if weight <= 0:
                print("Weight must be positive. Please try again.")
                continue
            break
        except ValueError:
            print("Please enter a valid number for weight.")
    
    while True:
        try:
            height = float(input("Enter your height in meters: "))
            if height <= 0:
                print("Height must be positive. Please try again.")
                continue
            break
        except ValueError:
            print("Please enter a valid number for height.")
    
    return weight, height

def display_results(bmi: float, category: str, recommendation: str):
    """
    Display BMI calculation results in a formatted way
    
    Args:
        bmi: Calculated BMI value
        category: BMI category
        recommendation: Health recommendation
    """
    print("\n" + "="*50)
    print("BMI CALCULATION RESULTS")
    print("="*50)
    print(f"Your BMI: {bmi}")
    print(f"Category: {category}")
    print(f"\n{recommendation}")
    print("="*50)

def main():
    """
    Main function to run the BMI calculator
    """
    try:
        weight, height = get_user_input()
        bmi = calculate_bmi(weight, height)
        category = get_bmi_category(bmi)
        recommendation = get_health_recommendation(category)
        
        display_results(bmi, category, recommendation)
        
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    main()