# API Test Cases with Pytest

This project contains pytest test cases for API endpoints using the `requests` module.

## Project Structure

```
apitesting/
├── tests/
│   └── test_api.py           # API test cases
├── requirements.txt           # Project dependencies
└── README.md                  # This file
```

## Test Cases

### TestAPIEndpoints

1. **test_response_status_code** - Validates that the API endpoint returns HTTP status code 200
2. **test_response_body_not_empty** - Validates that the API response body is not empty and contains valid JSON data

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run tests:
```bash
pytest tests/test_api.py -v
```

3. Run specific test:
```bash
pytest tests/test_api.py::TestAPIEndpoints::test_response_status_code -v
```

## Dependencies

- **pytest** - Testing framework
- **requests** - HTTP library for API calls
