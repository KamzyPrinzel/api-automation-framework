# API Automation Framework (PyTest + Requests)

# Overview
This project is a scalable API automation testing framework built with Python, PyTest, and Requests.
It follows a Service Object Model (API equivalent of Page Object Model) to ensure clean, reusable,
and maintainable test code.

The framework validates RESTful APIs using real-world public endpoints and supports CRUD operations,
assertions, and reporting. It is designed to run both locally and in CI pipelines for remote execution.

---

# Tech Stack
- Python 3.10+
- Requests
- PyTest
- Allure Reports
- GitHub Actions (CI)

---

# Framework Architecture
api-automation-framework/
│
├── services/ # API service layer (POM-style)
├── tests/ # Test cases
├── reports/ # Allure test results
├── pytest.ini
├── requirements.txt
└── README.md


---

# APIs Covered
This framework tests multiple real-world APIs:

- ReqRes – User management (CRUD)
- JSONPlaceholder – Posts and content APIs
- Fake Store API – E-commerce product APIs
- Open Brewery API – Public data APIs

---

#Test Coverage
- GET requests (data retrieval)
- POST requests (data creation)
- PUT requests (data updates)
- DELETE requests (data deletion)
- Positive and validation assertions
- Response status code verification
- Response body validation

---

# How to Run Tests Locally

# Clone the repository
```bash
git clone https://github.com/KamzyPrinzel/api-automation-framework.git
cd api-automation-framework

# Install dependencies
pip install -r requirements.txt

# Run tests
pytest

# View Allure Report
allure serve reports/allure-results