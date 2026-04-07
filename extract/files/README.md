# 🧪 Python API Testing Project

A clean, beginner-friendly REST API test suite built with **pytest** and **requests**.  
Tests are written against the free public API: [JSONPlaceholder](https://jsonplaceholder.typicode.com)

---

## 📁 Project Structure

```
api_testing_project/
│
├── tests/
│   ├── test_posts.py        # Tests for /posts endpoint (GET, POST, filtering)
│   ├── test_users.py        # Tests for /users endpoint (schema, nested objects)
│   └── test_edge_cases.py   # Edge cases: 404s, headers, content-type
│
├── utils/
│   └── helpers.py           # Reusable helper functions (get, post, assertions)
│
├── requirements.txt         # Project dependencies
├── pytest.ini               # Pytest configuration
└── README.md
```

---

## ✅ What's Being Tested

| Area | Details |
|---|---|
| Status Codes | 200, 201, 404 |
| Response Schema | Required fields present |
| Data Types | int, str, bool validation |
| Response Time | Under 3 seconds |
| Filtering | Query params like `?userId=1` |
| Nested JSON | Address, company objects |
| Edge Cases | Invalid IDs, empty payloads, headers |
| Parametrized Tests | Multiple users tested in one test |

---

## 🚀 How to Run

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/api-testing-project.git
cd api-testing-project
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Run all tests
```bash
pytest
```

### 4. Run with detailed output
```bash
pytest -v
```

### 5. Run a specific test file
```bash
pytest tests/test_posts.py
```

### 6. Generate an HTML report
```bash
pytest --html=report.html
```

---

## 🛠️ Tech Stack

- **Python 3.8+**
- **pytest** — test framework
- **requests** — HTTP library
- **pytest-html** — HTML test reports

---

## 📌 API Used

[JSONPlaceholder](https://jsonplaceholder.typicode.com) — a free, open REST API for testing and prototyping.

| Endpoint | Description |
|---|---|
| `/posts` | 100 sample blog posts |
| `/users` | 10 sample users |
| `/posts/{id}/comments` | Comments for a post |
| `/users/{id}/todos` | Todos for a user |

---

## 💡 Key Concepts Demonstrated

- REST API testing with `GET` and `POST`
- JSON response validation (schema + data types)
- Parametrized tests with `@pytest.mark.parametrize`
- Reusable utility/helper functions
- Edge case and negative testing
- Clean project structure ready for CI/CD
