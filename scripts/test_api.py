import json

import requests


def main():
    base_url = "http://127.0.0.1:8000/api"
    headers = {"Content-Type": "application/json"}

    sample_transactions = [
        {
            "name": "KFC",
            "category": "Food",
            "date": "2024-01-15",
            "amount": 25.50,
            "timestamp": "2024-01-15T14:30:00Z",
            "messageId": "txn_123",
        },
        {
            "name": "Uber",
            "category": "Transportation",
            "date": "2024-01-16",
            "amount": 15.00,
            "timestamp": "2024-01-16T09:30:00Z",
            "messageId": "txn_124",
        },
        {
            "name": "Shoprite",
            "category": "Food",
            "date": "2024-01-17",
            "amount": 45.75,
            "timestamp": "2024-01-17T18:45:00Z",
            "messageId": "txn_125",
        },
        {
            "name": "Netflix",
            "category": "Entertainment",
            "date": "2024-01-18",
            "amount": 12.99,
            "timestamp": "2024-01-18T20:00:00Z",
            "messageId": "txn_126",
        },
        {
            "name": "Mtn Mobile Money",
            "category": "Utilities",
            "date": "2024-01-19",
            "amount": 20.00,
            "timestamp": "2024-01-19T10:30:00Z",
            "messageId": "txn_127",
        },
        {
            "name": "Trotro",
            "category": "Transportation",
            "date": "2024-01-20",
            "amount": 8.50,
            "timestamp": "2024-01-20T07:15:00Z",
            "messageId": "txn_128",
        },
        {
            "name": "Pharmacy",
            "category": "Healthcare",
            "date": "2024-01-21",
            "amount": 35.25,
            "timestamp": "2024-01-21T14:20:00Z",
            "messageId": "txn_129",
        },
    ]

    print("Testing /wrapped/generate/ ...")
    response = requests.post(
        f"{base_url}/wrapped/generate/",
        headers=headers,
        data=json.dumps({"transactions": sample_transactions, "user_name": "John"}),
    )

    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print("Response received successfully!")
        print(f"Number of slides: {len(data.get('slides', []))}")
        print("\nSlides generated:")
        for i, slide in enumerate(data.get("slides", []), 1):
            print(
                f"{i}. {slide.get('title', 'Unknown')}: {slide.get('message', 'No message')}"
            )
    else:
        print(f"Error response: {response.text}")


if __name__ == "__main__":
    main()
