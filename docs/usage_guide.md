# Usage Guide

## In-Memory Columnar DB Usage

### Installation
1. Clone the repository.
2. Install dependencies using `pip install -r requirements.txt`.
3. Run the tests with `make test`.

### Basic Usage
1. **Import the necessary modules**:
   ```python
   from src.columnar_storage import ColumnarStorage
   from src.dictionary_compression import DictionaryCompressor
   from src.vectorized_scan import VectorizedScanner
   ```
2. **Initialize the modules**:
   ```python
   storage = ColumnarStorage()
   compressor = DictionaryCompressor()
   scanner = VectorizedScanner()
   ```
3. **Insert data into the storage**:
   ```python
   data = np.array([1, 2, 3, 4, 5])
   storage.insert('column1', data)
   ```
4. **Read data from the storage**:
   ```python
   read_data = storage.read('column1')
   ```
5. **Compress and decompress data**:
   ```python
   compressed_data = compressor.compress(data)
   decompressed_data = compressor.decompress(compressed_data)
   ```
6. **Perform vectorized scan**:
   ```python
   scan_results = scanner.scan(['column1'])
   ```