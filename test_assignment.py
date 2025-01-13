"""
* Name         : <program name>
* Author       : <your name>
* Created      : <Creation Date>
* Course       : CIS189
* IDE          : <Your python tool name>
* Description  : <What the program does>
*
* Academic Honesty: I attest that this is my original work.
* I have not used unauthorized source code, either modified or
* unmodified.       
"""

import unittest
import assignment  # Assuming the student's file is named assignment.py

class TestAssignment(unittest.TestCase):

    def test_docstring(self):
        """Check if there is a docstring at the top of the file"""
        self.assertIsNotNone(assignment.__doc__)

    def test_quantity(self):
        """Check if 'quantity' exists and is an int"""
        self.assertTrue(hasattr(assignment, 'quantity'))
        self.assertIsInstance(assignment.quantity, int)

    def test_item(self):
        """Check if 'item' exists and is a string"""
        self.assertTrue(hasattr(assignment, 'item'))
        self.assertIsInstance(assignment.item, str)

    def test_size(self):
        """Check if 'size' exists and is a float"""
        self.assertTrue(hasattr(assignment, 'size'))
        self.assertIsInstance(assignment.size, float)

    def test_print_statements(self):
        """Check if both print statements are present"""
        with open('assignment.py', 'r') as file:
            content = file.read()
            self.assertIn('print(f"{assignment.quantity} {assignment.item}s size {assignment.size}")', content)
            self.assertIn('print(f"{assignment.item}s are ${price}")', content)

if __name__ == '__main__':
    unittest.main()