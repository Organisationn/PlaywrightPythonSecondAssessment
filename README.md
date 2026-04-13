# ✈️ Playwright Python Automation Framework – BlazeDemo

## 📌 Project Overview

This project is an **end-to-end UI test automation framework** built using **Playwright (Python)** and **Pytest**. It automates the flight booking flow of the BlazeDemo application using a **Page Object Model (POM)** design pattern and **data-driven testing** with JSON.

The framework is integrated with **GitHub Actions CI/CD**, enabling automated test execution on every code push.

---

## 🚀 Tech Stack

* **Automation Tool:** Playwright (Python)
* **Test Framework:** Pytest
* **Language:** Python 3.10
* **Design Pattern:** Page Object Model (POM)
* **Data Handling:** JSON
* **CI/CD:** GitHub Actions
* **Reporting:** pytest-html
* **Environment Management:** python-dotenv

---

## 📂 Project Structure

```
project-root/
│
├── pages/
│   ├── home_page.py
│   ├── flights_page.py
│   └── purchase_page.py
│
├── tests/
│   └── test_e2e_demo.py
│
├── testdata/
│   └── purchaseform.json
│
├── conftest.py
├── requirements.txt
└── .github/workflows/playwright-python.yml
```

---

## 🧪 Test Scenario Covered

### ✅ End-to-End Flight Booking Flow

1. Navigate to application URL
2. Select departure and destination cities
3. Click on **Find Flights**
4. Verify Flights page is loaded
5. Choose a specific flight
6. Fill purchase form using JSON test data
7. Click **Purchase Flight**
8. Verify success message:

   ```
   Thank you for your purchase today!
   ```

---

## 🧱 Page Object Model Implementation

### 🏠 HomePage

* Select departure and destination cities
* Click "Find Flights"
* Validate homepage elements

### ✈️ FlightsPage

* Validate flights page load
* Select a flight dynamically using flight number

### 💳 PurchasePage

* Fill booking form using JSON data
* Submit purchase
* Validate confirmation message

---

## 📊 Data-Driven Testing

Test data is stored in JSON format:

```json
[
  {
    "fullname": "Manorama Sahoo",
    "address": "Lane1",
    "city": "Bangalore",
    "state": "Karnataka",
    "zipcode": "560037",
    "ccnumber": "11223344",
    "ccmonth": "12",
    "ccyear": "2026",
    "nameoncard": "Manorama Sahoo"
  }
]
```

* Supports **multiple test iterations**
* Improves **scalability and maintainability**

---

## ⚙️ Setup & Installation

### 1. Clone the repository

```
git clone <repo-url>
cd <project-folder>
```

### 2. Create virtual environment (optional)

```
python -m venv venv
source venv/bin/activate   # Linux/Mac
venv\Scripts\activate      # Windows
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Install Playwright browsers

```
playwright install
```

---

## ▶️ Running Tests

```
pytest -v
```

### Generate HTML Report

```
pytest --html=report.html --self-contained-html
```

---

## 🌍 Environment Configuration

Environment variables are managed using `.env`:

```
BASE_URL_PYTHON_SECOND=https://blazedemo.com
```

In CI, this is configured securely using **GitHub Secrets**.

---

## 🔁 CI/CD Integration (GitHub Actions)

* Automatically triggers on:

  * Push to `main` branch
  * Pull Requests

### Pipeline Steps:

1. Checkout code
2. Setup Python
3. Install dependencies
4. Install Playwright browsers
5. Run tests
6. Generate HTML report
7. Upload report as artifact

---

## 📸 Reporting

* HTML report generated using `pytest-html`
* Includes:

  * Test results
  * Pass/Fail status
  * Execution details

---

## 💡 Key Highlights

✔ Clean **Page Object Model design**
✔ **Data-driven testing** using JSON
✔ **CI/CD integration** with GitHub Actions
✔ Cross-browser capable (Playwright)
✔ Scalable and maintainable framework
✔ Industry-standard automation practices

---

## 👩‍💻 Author

**Manorama Sahoo**
QA Automation Engineer | Playwright | Selenium | API Testing

---

## ⭐ Conclusion

This project demonstrates a **production-ready automation framework** with modern tools and best practices, suitable for real-world QA automation and CI/CD pipelines.

---
