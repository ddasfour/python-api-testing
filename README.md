# 🧪 Python API Testing Project

A REST API test suite built with **pytest** and **requests** to demonstrate
API testing skills including validation, edge cases, and test structure.

---

## ✅ Test Results
![Test Results](https://github.com/user-attachments/assets/827a925e-c879-4e0f-9bc8-9d80441f0c8b)

---

## 📁 Project Structure

api_testing_project/
├── tests/
│   ├── test_posts.py        # GET, POST, filtering tests
│   ├── test_users.py        # Schema, nested JSON, todos
│   └── test_edge_cases.py   # 404s, headers, content-type
├── utils/
│   └── helpers.py           # Reusable helper functions
├── requirements.txt
└── pytest.ini

---

## 🚀 How to Run

pip install -r requirements.txt
pytest

---

## 🛠️ Tech Stack
- Python 3.13
- pytest
- requests

---

## 📌 API Tested
JSONPlaceholder - https://jsonplaceholder.typicode.com
A free public REST API used for testing and prototyping.

---

## 💡 What I Tested
- ✅ GET & POST requests
- ✅ Status code validation (200, 201, 404)
- ✅ JSON schema & data type checks
- ✅ Response time under 3 seconds
- ✅ Parametrized tests
- ✅ Edge cases & negative testing
