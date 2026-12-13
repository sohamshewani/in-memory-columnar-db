# tests/test_columnar_storage.py

import unittest
import numpy as np
from src.columnar_storage import ColumnarStorage
from src.errors import StorageError, RetrievalError, CompressionError

class TestColumnarStorage(unittest.TestCase):
    def setUp(self):
        self.storage = ColumnarStorage()

    def test_insert_data(self):
        data = np.array([1, 2, 3, 4, 5])
        self.storage.insert('column1', data)
        self.assertTrue(self.storage.read('column1').all() == data.all())

    def test_read_data(self):
        data = np.array([1, 2, 3, 4, 5])
        self.storage.insert('column1', data)
        read_data = self.storage.read('column1')
        self.assertTrue(read_data.all() == data.all())

    def test_compression_error(self):
        data = np.array([1, 2, 3, 4, 5])
        with self.assertRaises(CompressionError):
            self.storage.insert('column1', data)

    def test_retrieval_error(self):
        with self.assertRaises(RetrievalError):
            self.storage.read('nonexistent_column')

if __name__ == '__main__':
    unittest.main()