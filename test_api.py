
import requests


def test_create_transfer_api():
    url = "https://jsonplaceholder.typicode.com/posts"

    payload = {
        "senderId": "USR_9981",
        "receiverId": "USR_4420",
        "amount": 2500.50,
        "currency": "INR",
        "idempotencyKey": "txn-uuid-12345"
    }

    response = requests.post(url, json=payload)

    assert response.status_code == 201
    assert "application/json" in response.headers["Content-Type"]

    data = response.json()

    assert data["senderId"] == "USR_9981"
    assert data["receiverId"] == "USR_4420"
    assert data["amount"] == 2500.50
    assert data["currency"] == "INR"
    assert "id" in data

    response_time = response.elapsed.total_seconds() * 1000
    print(f"API Response Time: {response_time:.2f} ms")

    if response_time < 1000:
        print("Performance Target: Achieved")
    else:
        print("Performance Target: Not Achieved")
