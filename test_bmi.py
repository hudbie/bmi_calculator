"""
Unit tests for BMI Calculator
"""

import unittest
from bmi_calculator import calculate_bmi, get_bmi_category, get_health_recommendation

class TestBMICalculator(unittest.TestCase):
    
    def test_calculate_bmi_normal(self):
        """Test BMI calculation with normal values"""
        self.assertEqual(calculate_bmi(70, 1.75), 22.9)
        self.assertEqual(calculate_bmi(60, 1.65), 22.0)
    
    def test_calculate_bmi_edge_cases(self):
        """Test BMI calculation with edge cases"""
        self.assertEqual(calculate_bmi(1, 1), 1.0)
        self.assertEqual(calculate_bmi(100, 2), 25.0)
    
    def test_calculate_bmi_invalid_input(self):
        """Test BMI calculation with invalid input"""
        with self.assertRaises(ValueError):
            calculate_bmi(0, 1.75)
        with self.assertRaises(ValueError):
            calculate_bmi(70, 0)
        with self.assertRaises(ValueError):
            calculate_bmi(-50, 1.75)
    
    def test_get_bmi_category(self):
        """Test BMI category classification"""
        self.assertEqual(get_bmi_category(17.5), "Underweight")
        self.assertEqual(get_bmi_category(22.0), "Normal weight")
        self.assertEqual(get_bmi_category(27.5), "Overweight")
        self.assertEqual(get_bmi_category(32.0), "Obese")
    
    def test_get_health_recommendation(self):
        """Test health recommendations for each category"""
        self.assertIn("increasing calorie intake", get_health_recommendation("Underweight"))
        self.assertIn("Maintain healthy lifestyle", get_health_recommendation("Normal weight"))
        self.assertIn("moderate calorie reduction", get_health_recommendation("Overweight"))
        self.assertIn("Consult healthcare provider", get_health_recommendation("Obese"))

if __name__ == '__main__':
    unittest.main()