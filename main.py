"""
Main BMI Calculator Application
Provides user interface for BMI calculation
"""

from bmi_calculator import calculate_bmi, get_bmi_category, get_health_recommendation

def get_user_input() -> tuple:
    """
    Get and validate user input for weight and height
    
    Returns:
        tuple: (weight, height) as floats
    """
    while True:
        try:
            weight = float(input("Enter your weight in kilograms: "))
            height = float(input("Enter your height in meters: "))
            
            if weight <= 0 or height <= 0:
                print("Please enter positive values for weight and height.\n")
                continue
                
            return weight, height
            
        except ValueError:
            print("Please enter valid numbers for weight and height.\n")

def display_results(bmi: float, category: str, recommendation: str) -> None:
    """
    Display BMI calculation results in a formatted way
    
    Args:
        bmi (float): Calculated BMI value
        category (str): BMI category
        recommendation (str): Health recommendation
    """
    print("\n" + "="*50)
    print("BMI CALCULATION RESULTS")
    print("="*50)
    print(f"Your BMI: {bmi}")
    print(f"Category: {category}")
    print(f"Health Advice: {recommendation}")
    print("="*50)

def main():
    """
    Main function to run the BMI calculator application
    """
    print("Welcome to the BMI Calculator!")
    print("This tool calculates your Body Mass Index and provides health recommendations.\n")
    
    try:
        weight, height = get_user_input()
        
        # Calculate BMI and get recommendations
        bmi = calculate_bmi(weight, height)
        category = get_bmi_category(bmi)
        recommendation = get_health_recommendation(category)
        
        # Display results
        display_results(bmi, category, recommendation)
        
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    main()