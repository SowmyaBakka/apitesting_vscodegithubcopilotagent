# Python API Testing Project

This workspace contains pytest API test cases with requests module integration.

## Project Details

- **Language**: Python
- **Testing Framework**: pytest
- **HTTP Library**: requests
- **Purpose**: API endpoint validation with response code and body checks

## Test Coverage

- Status code validation (HTTP 200)
- Response body non-empty validation

## To Run Tests

```bash
pip install -r requirements.txt
pytest tests/test_api.py -v
```
