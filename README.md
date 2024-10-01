## BMI Calculator - Usage Instructions

### Overview
This is a simple Python application that calculates Body Mass Index (BMI) and provides health category recommendations based on the result.

### Files Description
1. **`bmi_calculator.py`** - Core BMI calculation functions
2. **`main.py`** - Main application with user interface
3. **`test_bmi.py`** - Unit tests for verification
4. **`requirements.txt`** - Project dependencies (none required)

### How to Use

#### Basic Usage
1. Run the main application:
   ```bash
   python main.py
   ```

2. Follow the prompts:
   - Enter your weight in kilograms (e.g., 70)
   - Enter your height in meters (e.g., 1.75)

3. View your results including:
   - Your BMI value
   - Health category
   - Personalized recommendation

#### Example Output
```
Welcome to the BMI Calculator!
This tool calculates your Body Mass Index and provides health recommendations.

Enter your weight in kilograms: 70
Enter your height in meters: 1.75

==================================================
BMI CALCULATION RESULTS
==================================================
Your BMI: 22.9
Category: Normal weight
Health Advice: Recommendation: Maintain healthy lifestyle with balanced diet and regular exercise
==================================================
```

### Running Tests
To verify the functionality, run the unit tests:
```bash
python test_bmi.py
```

### BMI Categories
- **Underweight**: BMI < 18.5
- **Normal weight**: 18.5 ≤ BMI < 25
- **Overweight**: 25 ≤ BMI < 30
- **Obese**: BMI ≥ 30

### Requirements
- Python 3.6 or higher
- No external libraries required

### Notes
- Weight should be entered in kilograms (kg)
- Height should be entered in meters (m)
- The application includes input validation and error handling
- Results are for informational purposes only - consult healthcare professionals for medical advice