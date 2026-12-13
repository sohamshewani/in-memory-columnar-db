# tests/test_utils.py

import unittest
import numpy as np
from src.utils import ThreadSafeBuffer

class TestThreadSafeBuffer(unittest.TestCase):
    def setUp(self):
        self.buffer = ThreadSafeBuffer()

    def test_insert(self):
        data = np.array([1, 2, 3, 4, 5])
        self.buffer.insert('column1', data)
        self.assertTrue(self.buffer.read('column1').all() == data.all())

    def test_read(self):
        data = np.array([1, 2, 3, 4, 5])
        self.buffer.insert('column1', data)
        read_data = self.buffer.read('column1')
        self.assertTrue(read_data.all() == data.all())

    def test_is_full(self):
        for _ in range(100):
            self.buffer.insert('column1', np.array([1, 2, 3, 4, 5]))
        self.assertTrue(self.buffer.is_full())

if __name__ == '__main__':
    unittest.main()