# test_fortranfudge.py
"""
Tests for FortranFudge module.
"""

import unittest
from fortranfudge import FortranFudge

class TestFortranFudge(unittest.TestCase):
    """Test cases for FortranFudge class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = FortranFudge()
        self.assertIsInstance(instance, FortranFudge)
        
    def test_run_method(self):
        """Test the run method."""
        instance = FortranFudge()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
