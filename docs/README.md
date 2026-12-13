# Documentation

## In-Memory Columnar DB Documentation

### Usage Guide
- **Installation**
  - Clone the repository.
  - Install dependencies using `pip install -r requirements.txt`.
  - Run the tests with `make test`.
- **Usage**
  - For detailed usage, refer to the `src/columnar_storage.py` file.

## Design
- **Core Modules**:
  - `columnar_storage.py`: Handles data storage and retrieval.
  - `dictionary_compression.py`: Implements dictionary compression techniques.
  - `vectorized_scan.py`: Supports vectorized scan operations.
- **Utilities**:
  - `errors.py`: Defines error handling mechanisms.
  - `utils.py`: Contains utility functions.