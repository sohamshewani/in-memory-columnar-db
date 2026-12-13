# src/utils.py

import numpy as np
from threading import Lock

class ThreadSafeBuffer:
    def __init__(self):
        self.buffer = []
        self.lock = Lock()

    def insert(self, data):
        with self.lock:
            self.buffer.append(data)

    def read(self, column_name):
        with self.lock:
            if column_name in self.buffer:
                return self.buffer[column_name]
            else:
                raise KeyError(f'Column {column_name} not found in buffer.')

    def is_full(self):
        with self.lock:
            return len(self.buffer) >= 100
