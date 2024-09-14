"""
BMI Calculator Module
Contains functions for calculating BMI and determining health categories
"""

def calculate_bmi(weight: float, height: float) -> float:
    """
    Calculate BMI using the formula: weight (kg) / height (m) squared
    
    Args:
        weight: Weight in kilograms
        height: Height in meters
    
    Returns:
        BMI value rounded to 2 decimal places
    """
    if height <= 0:
        raise ValueError("Height must be greater than 0")
    if weight <= 0:
        raise ValueError("Weight must be greater than 0")
    
    bmi = weight / (height ** 2)
    return round(bmi, 2)

def get_bmi_category(bmi: float) -> str:
    """
    Determine health category based on BMI value
    
    Args:
        bmi: BMI value
    
    Returns:
        Health category string
    """
    if bmi < 18.5:
        return "Underweight"
    elif 18.5 <= bmi < 25:
        return "Normal weight"
    elif 25 <= bmi < 30:
        return "Overweight"
    else:
        return "Obese"

def get_health_recommendation(category: str) -> str:
    """
    Provide health recommendations based on BMI category
    
    Args:
        category: BMI category string
    
    Returns:
        Health recommendation string
    """
    recommendations = {
        "Underweight": "Recommendation: Consider increasing calorie intake with nutrient-rich foods and strength training to build muscle mass.",
        "Normal weight": "Recommendation: Maintain your current healthy lifestyle with balanced diet and regular exercise.",
        "Overweight": "Recommendation: Consider moderate calorie reduction and increase physical activity. Consult healthcare provider for personalized plan.",
        "Obese": "Recommendation: Seek medical advice for comprehensive weight management plan including diet, exercise, and lifestyle changes."
    }
    return recommendations.get(category, "No specific recommendation available.")