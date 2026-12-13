# tests/test_errors.py

import unittest

class TestErrors(unittest.TestCase):
    def test_storage_error(self):
        with self.assertRaises(StorageError):
            raise StorageError('Storage error occurred.')

    def test_retrieval_error(self):
        with self.assertRaises(RetrievalError):
            raise RetrievalError('Retrieval error occurred.')

    def test_compression_error(self):
        with self.assertRaises(CompressionError):
            raise CompressionError('Compression error occurred.')

    def test_decompression_error(self):
        with self.assertRaises(DecompressionError):
            raise DecompressionError('Decompression error occurred.')

    def test_scan_error(self):
        with self.assertRaises(ScanError):
            raise ScanError('Scan error occurred.')

if __name__ == '__main__':
    unittest.main()