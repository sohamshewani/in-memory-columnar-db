# Design Documentation

## In-Memory Columnar DB Design

### Overview
The system consists of three core modules: `columnar_storage.py`, `dictionary_compression.py`, and `vectorized_scan.py`. These modules handle data storage, compression, and scanning, respectively. The system also includes a set of utility functions for managing thread-safe buffers and error handling.

### Core Modules
- **ColumnarStorage**
  - **Purpose**: Manages data storage and retrieval in an in-memory columnar format.
  - **Components**:
    - `insert`: Inserts data into the columnar storage.
    - `read`: Retrieves data from the columnar storage.
- **DictionaryCompressor**
  - **Purpose**: Implements dictionary compression for data storage.
  - **Components**:
    - `compress`: Compresses data using dictionary compression.
    - `decompress`: Decompresses data using dictionary compression.
- **VectorizedScanner**
  - **Purpose**: Supports vectorized scan operations on the columnar storage.
  - **Components**:
    - `scan`: Performs vectorized scans on the columnar storage.

### Utilities
- **ThreadSafeBuffer**
  - **Purpose**: Manages thread-safe data buffering.
  - **Components**:
    - `insert`: Inserts data into the buffer.
    - `read`: Reads data from the buffer.
    - `is_full`: Checks if the buffer is full.
- **Errors**
  - **Purpose**: Defines custom error classes for error handling.