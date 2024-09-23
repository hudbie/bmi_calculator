"""
Main BMI Calculator Application
Entry point for the BMI calculator program
"""

from bmi_calculator import calculate_bmi, get_bmi_category
from user_interface import get_user_input, display_results

def main():
    """
    Main function to run the BMI calculator application
    """
    print("Welcome to the BMI Calculator!")
    print("This tool calculates your Body Mass Index and provides health recommendations.\n")
    
    try:
        # Get user input
        weight, height = get_user_input()
        
        # Calculate BMI
        bmi = calculate_bmi(weight, height)
        
        # Get category and recommendation
        category, recommendation = get_bmi_category(bmi)
        
        # Display results
        display_results(weight, height, bmi, category, recommendation)
        
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\nAn error occurred: {e}")

if __name__ == "__main__":
    main()