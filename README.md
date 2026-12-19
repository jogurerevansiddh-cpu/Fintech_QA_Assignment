# Fintech Mobile App QA Automation Assignment

## 1. Project Overview

This project demonstrates Manual Testing, Mobile Automation Testing, and API Testing for a sample Fintech application scenario called PaySwift.

The project focuses on login validation, money transfer scenarios, mobile application testing, API response validation, and defect reporting.

## 2. Tools & Technologies

- Python 3.15
- Pytest
- Appium
- Android Studio Emulator
- Sauce Labs MyDemoApp
- Postman
- Requests Library
- Selenium
- Visual Studio Code

## 3. Project Structure

```text
Fintech_QA_Assignment/
│
├── Screenshots/
│   ├── 01_Pytest_Execution.png
│   ├── 02_Postman_Response.png
│   ├── 03_Postman_Test_Results.png
│   ├── 04_Mobile_Automation_Passed.png
│   ├── 05_All_Mobile_Tests_Passed.png
│   └── 06_API_Pytest_Execution.png
│
├── Manual_Testing/
│   └── Manual_Test_Cases.md
│
├── tests/
│   ├── api/
│   │   └── test_api.py
│   │
│   ├── mobile/
│   │   ├── conftest.py
│   │   ├── test_mobile_app.py
│   │   ├── test_negative_login.py
│   │   └── test_scroll.py
│   │
│   └── unit/
│       └── test_transfer.py
│
├── Fintech_API_Collection.json
│
└── README.md
```

## 4. Manual Testing

Manual testing documentation is available in the Manual_Testing folder.

It includes:

- 10 test scenarios.
- 4 detailed test cases.
- Positive and negative testing.
- Account lock validation.
- Transfer amount validation.
- Network interruption scenario.
- Jira-style defect report for duplicate payment requests.

## 5. Mobile Automation Testing

Mobile automation is implemented using Appium with Python and Pytest on the Sauce Labs MyDemoApp Android demo application.

### Automated Test Scenarios

1. Verify product screen and add product to cart.
2. Verify locked-out user login error message.
3. Verify product list scrolling functionality.

### Framework Features

- Appium-based mobile automation.
- Explicit waits.
- Pytest test execution.
- Screenshot capture on test failure through the configured fixture.

### Mobile Test Execution Command

```bash
py -m pytest tests/mobile -v -s
```

Latest combined mobile execution: 3 tests passed.

## 6. API Testing

API testing is implemented using Postman and Python Requests.

### API Endpoint

`POST https://jsonplaceholder.typicode.com/posts`

### Test Validations

- HTTP Status Code: 201.
- Response Content-Type: application/json.
- Sender ID validation.
- Receiver ID validation.
- Amount validation.
- Currency validation.
- Transaction ID field validation.
- Response time measurement.

### API Test Execution Command

```bash
py -m pytest tests/api -v -s
```

### API Test Execution Result

- Functional API validations: PASSED.
- HTTP Status Code: 201.
- Response Content-Type: application/json.
- Response body validations: PASSED.
- Measured response time: 1019.89 ms.
- Performance target: NOT ACHIEVED.
- Expected response time: Below 1000 ms.

Note: Response time may vary due to the external JSONPlaceholder demo API and network conditions. Performance results are reported separately from functional test results.

### API Collection

Postman collection is available in:

`Fintech_API_Collection.json`

## 7. Unit Testing

Unit testing is implemented using Python and Pytest.

### Execution Command

```bash
py -m pytest tests/unit -v -s
```

## 8. Installation and Prerequisites

Install required Python dependencies:

```bash
pip install pytest appium-python-client requests selenium
```

Prerequisites for mobile automation:

- Android Studio.
- Android Emulator.
- Appium Server.
- UiAutomator2 driver.
- Sauce Labs MyDemoApp installed on the emulator.

## 9. Test Execution Evidence

Screenshots of mobile automation, API testing, Postman results, and Pytest execution are available in the Screenshots folder.

## 10. Important Testing Limitation

JSONPlaceholder is a demo API and does not perform real financial transactions.

Actual PaySwift backend validations such as duplicate idempotency key handling, insufficient balance, OTP authentication, and JWT validation are documented as test scenarios but are not verified against a real PaySwift backend.

Sauce Labs MyDemoApp is used as a demo Android application to demonstrate mobile automation concepts.

## 11. Conclusion

This assignment demonstrates practical knowledge of:

- Manual Testing.
- Mobile Automation Testing.
- API Testing.
- Test Scenario Design.
- Defect Reporting.
- Python and Pytest.
- Appium Automation.
- Postman Collection Testing.

## Author

QA Automation Engineer