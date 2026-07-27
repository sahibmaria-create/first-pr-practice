import unittest

from greet import farewell, greet


class TestGreet(unittest.TestCase):
    def test_greet_returns_expected_message(self):
        self.assertEqual(greet("world"), "Hello, world!")

    def test_farewell_returns_expected_message(self):
        self.assertEqual(farewell("world"), "Goodbye, world!")


if __name__ == "__main__":
    unittest.main()
