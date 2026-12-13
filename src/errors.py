# src/errors.py


class StorageError(Exception):
    pass

class RetrievalError(Exception):
    pass

class CompressionError(Exception):
    pass

class DecompressionError(Exception):
    pass

class ScanError(Exception):
    pass