"""
BMI Calculator Module
Contains functions for calculating BMI and determining health categories
"""

def calculate_bmi(weight: float, height: float) -> float:
    """
    Calculate BMI using weight (kg) and height (m)
    
    Args:
        weight (float): Weight in kilograms
        height (float): Height in meters
    
    Returns:
        float: BMI value rounded to 1 decimal place
    
    Raises:
        ValueError: If weight or height is not positive
    """
    if weight <= 0 or height <= 0:
        raise ValueError("Weight and height must be positive values")
    
    bmi = weight / (height ** 2)
    return round(bmi, 1)

def get_bmi_category(bmi: float) -> str:
    """
    Determine health category based on BMI value
    
    Args:
        bmi (float): BMI value
    
    Returns:
        str: Health category description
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
        category (str): BMI category
    
    Returns:
        str: Health recommendation
    """
    recommendations = {
        "Underweight": "Recommendation: Consider increasing calorie intake with nutrient-rich foods and strength training",
        "Normal weight": "Recommendation: Maintain healthy lifestyle with balanced diet and regular exercise",
        "Overweight": "Recommendation: Consider moderate calorie reduction and increased physical activity",
        "Obese": "Recommendation: Consult healthcare provider for personalized weight management plan"
    }
    return recommendations.get(category, "No specific recommendation available")