"""
BMI Calculator Module
Contains functions for calculating BMI and determining health categories
"""

def calculate_bmi(weight: float, height: float) -> float:
    """
    Calculate BMI using weight (kg) and height (m)
    
    Args:
        weight: Weight in kilograms
        height: Height in meters
    
    Returns:
        BMI value rounded to 1 decimal place
    
    Raises:
        ValueError: If weight or height is not positive
    """
    if weight <= 0 or height <= 0:
        raise ValueError("Weight and height must be positive values")
    
    bmi = weight / (height ** 2)
    return round(bmi, 1)

def get_bmi_category(bmi: float) -> tuple:
    """
    Determine BMI category and health recommendations
    
    Args:
        bmi: BMI value
    
    Returns:
        Tuple of (category, recommendation)
    """
    if bmi < 18.5:
        return "Underweight", "Consider consulting a nutritionist for healthy weight gain"
    elif 18.5 <= bmi < 25:
        return "Normal weight", "Maintain your current healthy lifestyle"
    elif 25 <= bmi < 30:
        return "Overweight", "Consider increasing physical activity and balanced diet"
    elif 30 <= bmi < 35:
        return "Obesity Class I", "Consult healthcare provider for weight management plan"
    elif 35 <= bmi < 40:
        return "Obesity Class II", "Seek medical advice for comprehensive weight management"
    else:
        return "Obesity Class III", "Urgent medical consultation recommended"