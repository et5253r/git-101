import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from greeting import greet


class GreetingTests(unittest.TestCase):
    def test_greet_uses_provided_name(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")

    def test_greet_with_empty_string(self):
        self.assertEqual(greet(""), "Hello, !")


if __name__ == "__main__":
    unittest.main()
