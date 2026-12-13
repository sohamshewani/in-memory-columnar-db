# src/dictionary_compression.py

import numpy as np
from utils import ThreadSafeBuffer
from errors import CompressionError, DecompressionError

class DictionaryCompressor:
    def __init__(self):
        self.dictionary = ThreadSafeBuffer()

    def compress(self, data):
        # Compress data using dictionary compression
        if not self.dictionary.is_full():
            self.dictionary.insert(data)
            return np.zeros_like(data)
        else:
            raise CompressionError('Dictionary buffer is full. Cannot compress data.')

    def decompress(self, compressed_data):
        # Decompress data using dictionary compression
        if compressed_data.size == 0:
            return self.dictionary.read(compressed_data)
        else:
            raise DecompressionError('Invalid compressed data.')