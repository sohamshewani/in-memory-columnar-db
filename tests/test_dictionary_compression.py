# tests/test_dictionary_compression.py

import unittest
import numpy as np
from src.dictionary_compression import DictionaryCompressor
from src.errors import CompressionError, DecompressionError

class TestDictionaryCompression(unittest.TestCase):
    def setUp(self):
        self.compressor = DictionaryCompressor()

    def test_compress_data(self):
        data = np.array([1, 2, 3, 4, 5])
        compressed_data = self.compressor.compress(data)
        self.assertTrue(compressed_data.size == 0)

    def test_decompress_data(self):
        data = np.array([1, 2, 3, 4, 5])
        compressed_data = self.compressor.compress(data)
        with self.assertRaises(DecompressionError):
            self.compressor.decompress(compressed_data)

if __name__ == '__main__':
    unittest.main()