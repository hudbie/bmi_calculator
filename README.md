## BMI Calculator - How to Use

### Overview
This is a simple Python application that calculates Body Mass Index (BMI) and provides health category recommendations based on the result.

### Files Structure
- `bmi_calculator.py` - Core BMI calculation functions
- `main.py` - Main application with user interface
- `test_bmi.py` - Unit tests for the BMI calculator
- `requirements.txt` - Project dependencies (none required)

### Installation
1. Ensure you have Python 3.6 or higher installed
2. Download all the Python files to the same directory
3. No additional packages required

### Running the Application

#### Method 1: Run the main application
```bash
python main.py
```

#### Method 2: Use the BMI calculator in your own code
```python
from bmi_calculator import calculate_bmi, get_bmi_category, get_health_recommendation

# Calculate BMI
bmi = calculate_bmi(70, 1.75)  # 70kg, 1.75m height

# Get category and recommendation
category = get_bmi_category(bmi)
recommendation = get_health_recommendation(category)

print(f"BMI: {bmi}, Category: {category}")
print(recommendation)
```

#### Method 3: Run unit tests
```bash
python test_bmi.py
```

### Input Requirements
- **Weight**: Enter in kilograms (kg)
- **Height**: Enter in meters (m)
  - Example: 1.75 meters = 175 cm

### BMI Categories
- **Underweight**: BMI < 18.5
- **Normal weight**: 18.5 ≤ BMI < 25
- **Overweight**: 25 ≤ BMI < 30
- **Obese**: BMI ≥ 30

### Features
- Input validation for positive numbers
- Error handling for invalid inputs
- Clear health recommendations for each category
- Unit tests for reliability
- Clean, modular code structure

### Notes
- BMI is a screening tool, not a diagnostic measure
- Consult healthcare professionals for personalized advice
- BMI may not accurately reflect body composition for athletes, elderly, or certain ethnic groups

### Example Usage
```
=== BMI Calculator ===
Please enter your details:
Enter your weight in kilograms: 70
Enter your height in meters: 1.75

==================================================
BMI CALCULATION RESULTS
==================================================
Your BMI: 22.86
Category: Normal weight

Recommendation: Maintain your current healthy lifestyle with balanced diet and regular exercise.
==================================================
```