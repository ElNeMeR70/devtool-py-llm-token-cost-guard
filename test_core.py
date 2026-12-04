import unittest
from core import estimate_tokens, budget_report, slice_to_budget

class TestTokenGuard(unittest.TestCase):
    def test_estimator_and_slicer(self):
        txt = "\n".join([f"line {i}: value = {i * 10}" for i in range(50)])
        rep = budget_report(txt, 200)
        self.assertGreater(rep["estimated_input_tokens"], 100)
        sliced = slice_to_budget(txt, 30)
        self.assertLessEqual(estimate_tokens(sliced), 30)

if __name__ == "__main__":
    unittest.main()
