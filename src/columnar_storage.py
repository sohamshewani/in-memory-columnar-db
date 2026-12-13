# src/columnar_storage.py

import numpy as np
from utils import ThreadSafeBuffer
from dictionary_compression import DictionaryCompressor
from vectorized_scan import VectorizedScanner
from errors import StorageError, RetrievalError, CompressionError, ScanError

class ColumnarStorage:
    def __init__(self):
        self.buffer = ThreadSafeBuffer()
        self.compressor = DictionaryCompressor()
        self.scanner = VectorizedScanner()

    def _compress_data(self, data):
        # Compress data using dictionary compression
        compressed_data = self.compressor.compress(data)
        return compressed_data

    def _decompress_data(self, compressed_data):
        # Decompress data using dictionary compression
        data = self.compressor.decompress(compressed_data)
        return data

    def _insert_data(self, column_name, data):
        # Insert data into the buffer
        self.buffer.insert(column_name, data)

    def _read_data(self, column_name):
        # Read data from the buffer
        data = self.buffer.read(column_name)
        return data

    def insert(self, column_name, data):
        try:
            compressed_data = self._compress_data(data)
            self._insert_data(column_name, compressed_data)
        except CompressionError as e:
            raise e

    def read(self, column_name):
        try:
            data = self._read_data(column_name)
            decompressed_data = self._decompress_data(data)
            return decompressed_data
        except RetrievalError as e:
            raise e
