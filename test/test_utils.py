import time
import unittest

from imgenc.utils import timer


class TestTimerDecorator(unittest.TestCase):
    def test_preserves_metadata_and_returns_result_and_elapsed(self):
        @timer
        def sample(x, y=1):
            """Sample docstring."""
            time.sleep(0.01)
            return x + y

        self.assertEqual(sample.__name__, "sample")
        self.assertEqual(sample.__doc__, "Sample docstring.")

        result, elapsed = sample(2, y=3)
        self.assertEqual(result, 5)
        self.assertIsInstance(elapsed, float)
        self.assertGreaterEqual(elapsed, 0.005)


if __name__ == "__main__":
    unittest.main()
