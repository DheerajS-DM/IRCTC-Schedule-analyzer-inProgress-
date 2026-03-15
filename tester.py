import unittest
import time
from engine import StatsEngine

class ProjectMetrics(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # We only pass the FILENAME string, not the loaded dataframe
        # This prevents the "method is not iterable" error
        cls.filename = "railway_data.csv"
        
        # Track total system initialization time
        start = time.time()
        cls.engine = StatsEngine(cls.filename)
        cls.init_duration = time.time() - start

    def test_regression_accuracy(self):
        """Metric: Model R-Squared check"""
        res = self.engine.run_regression()
        # Ensure the math logic is sound
        self.assertIn('r_squared', res)
        self.assertGreater(res['r_squared'], 0.1)
        print(f"\n[METRIC] Regression R^2: {res['r_squared']:.4f}")

    def test_anova_significance(self):
        """Metric: Statistical Significance check"""
        res = self.engine.run_anova()
        # Verify p-value is valid (between 0 and 1)
        self.assertTrue(0 <= res['p_val'] <= 1)
        status = "Significant" if res['significant'] else "Not Significant"
        print(f"[METRIC] ANOVA P-Value: {res['p_val']:.5f} ({status})")

    def test_execution_speed(self):
        """Metric: System Latency for 19k records"""
        # Benchmark for IT project efficiency
        self.assertLess(self.init_duration, 2.0)
        print(f"[METRIC] System Latency: {self.init_duration:.4f} seconds")

if __name__ == "__main__":
    print("--- INITIATING AUTOMATED QUALITY AUDIT ---")
    unittest.main()