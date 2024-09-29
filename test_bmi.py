"""
Test Module for BMI Calculator
Unit tests for BMI calculation functions
"""

import unittest
from bmi_calculator import calculate_bmi, get_bmi_category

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
            calculate_bmi(-5, 1.75)
    
    def test_bmi_categories(self):
        """Test BMI category classification"""
        # Underweight
        self.assertEqual(get_bmi_category(17.0)[0], "Underweight")
        
        # Normal weight
        self.assertEqual(get_bmi_category(22.0)[0], "Normal weight")
        
        # Overweight
        self.assertEqual(get_bmi_category(27.0)[0], "Overweight")
        
        # Obesity Class I
        self.assertEqual(get_bmi_category(32.0)[0], "Obesity Class I")
        
        # Obesity Class II
        self.assertEqual(get_bmi_category(37.0)[0], "Obesity Class II")
        
        # Obesity Class III
        self.assertEqual(get_bmi_category(42.0)[0], "Obesity Class III")

if __name__ == "__main__":
    unittest.main()