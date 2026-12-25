# test_onyxparser.py
"""
Tests for OnyxParser module.
"""

import unittest
from onyxparser import OnyxParser

class TestOnyxParser(unittest.TestCase):
    """Test cases for OnyxParser class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = OnyxParser()
        self.assertIsInstance(instance, OnyxParser)
        
    def test_run_method(self):
        """Test the run method."""
        instance = OnyxParser()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
