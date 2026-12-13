# src/vectorized_scan.py

import numpy as np
from utils import ThreadSafeBuffer
from errors import ScanError

class VectorizedScanner:
    def __init__(self):
        self.buffer = ThreadSafeBuffer()

    def scan(self, columns):
        # Vectorized scan operation
        if not self.buffer.is_full():
            raise ScanError('Buffer is empty. Cannot perform scan.')
        else:
            scan_results = self.buffer.read(columns)
            return scan_results