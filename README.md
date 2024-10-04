## BMI Calculator - Usage Guide

### Overview
This Python application calculates Body Mass Index (BMI) and provides health category recommendations based on WHO standards.

### Files Structure
- `bmi_calculator.py` - Core BMI calculation logic and category classification
- `user_interface.py` - Handles user input/output and display formatting
- `main.py` - Main application entry point
- `test_bmi.py` - Unit tests for the BMI calculator functions

### Requirements
- Python 3.6 or higher
- No external dependencies required

### How to Use

1. **Run the Application:**
   ```bash
   python main.py
   ```

2. **Input Your Data:**
   - Enter your weight in kilograms (e.g., 70)
   - Enter your height in meters (e.g., 1.75)

3. **View Results:**
   The program will display:
   - Your calculated BMI
   - Your BMI category (Underweight, Normal weight, etc.)
   - Health recommendations

### Example Usage
```
Welcome to the BMI Calculator!
This tool calculates your Body Mass Index and provides health recommendations.

Enter your weight in kilograms: 70
Enter your height in meters: 1.75

==================================================
BMI CALCULATION RESULTS
==================================================
Weight: 70 kg
Height: 1.75 m
BMI: 22.9
Category: Normal weight
Recommendation: Maintain your current healthy lifestyle
==================================================
```

### BMI Categories
- **Underweight**: BMI < 18.5
- **Normal weight**: 18.5 ≤ BMI < 25
- **Overweight**: 25 ≤ BMI < 30
- **Obesity Class I**: 30 ≤ BMI < 35
- **Obesity Class II**: 35 ≤ BMI < 40
- **Obesity Class III**: BMI ≥ 40

### Running Tests
To verify the functionality, run:
```bash
python test_bmi.py
```

### Notes
- Weight must be in kilograms
- Height must be in meters
- The application includes input validation for positive numbers
- Results are rounded to one decimal place
- Health recommendations are based on standard medical guidelines

### Disclaimer
This tool provides general health information and should not replace professional medical advice. Always consult healthcare providers for personalized health guidance.