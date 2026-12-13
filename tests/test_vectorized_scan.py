# tests/test_vectorized_scan.py

import unittest
import numpy as np
from src.vectorized_scan import VectorizedScanner
from src.errors import ScanError

class TestVectorizedScan(unittest.TestCase):
    def setUp(self):
        self.scanner = VectorizedScanner()

    def test_scan(self):
        data = np.array([1, 2, 3, 4, 5])
        self.scanner.insert('column1', data)
        scan_results = self.scanner.scan(['column1'])
        self.assertTrue(scan_results.all() == data.all())

    def test_scan_error(self):
        with self.assertRaises(ScanError):
            self.scanner.scan([])

if __name__ == '__main__':
    unittest.main()