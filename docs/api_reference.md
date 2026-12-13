# API Reference

## `ColumnarStorage` Class

### Methods
- **insert(column_name, data)**
  - **Description**: Inserts data into the columnar storage.
  - **Parameters**:
    - `column_name` (str): Name of the column.
    - `data` (numpy.ndarray): Data to be inserted.
  - **Raises**:
    - `StorageError`: If storage operation fails.
    - `CompressionError`: If data compression fails.

- **read(column_name)**
  - **Description**: Retrieves data from the columnar storage.
  - **Parameters**:
    - `column_name` (str): Name of the column.
  - **Returns**:
    - `numpy.ndarray`: Retrieved data.
  - **Raises**:
    - `RetrievalError`: If retrieval operation fails.
    - `DecompressionError`: If data decompression fails.

## `DictionaryCompressor` Class

### Methods
- **compress(data)**
  - **Description**: Compresses data using dictionary compression.
  - **Parameters**:
    - `data` (numpy.ndarray): Data to be compressed.
  - **Returns**:
    - `numpy.ndarray`: Compressed data.
  - **Raises**:
    - `CompressionError`: If compression fails.
- **decompress(compressed_data)**
  - **Description**: Decompresses data using dictionary compression.
  - **Parameters**:
    - `compressed_data` (numpy.ndarray): Compressed data to be decompressed.
  - **Returns**:
    - `numpy.ndarray`: Decompressed data.
  - **Raises**:
    - `DecompressionError`: If decompression fails.

## `VectorizedScanner` Class

### Methods
- **scan(columns)**
  - **Description**: Performs vectorized scan operations on the columnar storage.
  - **Parameters**:
    - `columns` (list of str): List of column names to scan.
  - **Returns**:
    - `numpy.ndarray`: Scan results.
  - **Raises**:
    - `ScanError`: If scan operation fails.

## `ThreadSafeBuffer` Class

### Methods
- **insert(column_name, data)**
  - **Description**: Inserts data into the thread-safe buffer.
  - **Parameters**:
    - `column_name` (str): Name of the column.
    - `data` (numpy.ndarray): Data to be inserted.
- **read(column_name)**
  - **Description**: Reads data from the thread-safe buffer.
  - **Parameters**:
    - `column_name` (str): Name of the column.
  - **Returns**:
    - `numpy.ndarray`: Retrieved data.
- **is_full()**
  - **Description**: Checks if the buffer is full.
  - **Returns**:
    - `bool`: True if the buffer is full, False otherwise.