import requests
import json

def main():
    base_url = "http://127.0.0.1:8000/api"
    headers = {"Content-Type": "application/json"}

    # Test welcome endpoint
    print("Testing /wrapped/welcome/ ...")
    response = requests.post(
        f"{base_url}/wrapped/welcome/",
        headers=headers,
        data=json.dumps({"user_name": "John"})
    )
    print(f"Status: {response.status_code}, Response: {response.json()}")
    print("-------------------")

    # Test top-category endpoint
    print("Testing /wrapped/top-category/ ...")
    response = requests.post(
        f"{base_url}/wrapped/top-category/",
        headers=headers,
        data=json.dumps({
            "top_category": "Food",
            "transaction_count": 15,
            "total_amount": 500,
            "currency": "GHS"
        })
    )
    print(f"Status: {response.status_code}, Response: {response.json()}")
    print("-------------------")

    # Test income-vs-spend endpoint
    print("Testing /wrapped/income-vs-spend/ ...")
    response = requests.post(
        f"{base_url}/wrapped/income-vs-spend/",
        headers=headers,
        data=json.dumps({
            "income": 2000,
            "total_spent": 1500,
            "currency": "GHS"
        })
    )
    print(f"Status: {response.status_code}, Response: {response.json()}")
    print("-------------------")

    # Test spending-breakdown endpoint
    print("Testing /wrapped/spending-breakdown/ ...")
    response = requests.post(
        f"{base_url}/wrapped/spending-breakdown/",
        headers=headers,
        data=json.dumps({
            "category_data": {
                "Food": 500,
                "Transportation": 300,
                "Entertainment": 200,
                "Utilities": 400
            }
        })
    )
    print(f"Status: {response.status_code}, Response: {response.json()}")
    print("-------------------")

    # Test biggest-transaction endpoint
    print("Testing /wrapped/biggest-transaction/ ...")
    response = requests.post(
        f"{base_url}/wrapped/biggest-transaction/",
        headers=headers,
        data=json.dumps({
            "largest_amount_category": "Electronics",
            "largest_amount": 850,
            "currency": "GHS"
        })
    )
    print(f"Status: {response.status_code}, Response: {response.json()}")
    print("-------------------")

    # Test wrap-up endpoint
    print("Testing /wrapped/wrap-up/ ...")
    response = requests.post(
        f"{base_url}/wrapped/wrap-up/",
        headers=headers,
        data=json.dumps({
            "total_transaction_count": 45,
            "total_category_count": 6
        })
    )
    print(f"Status: {response.status_code}, Response: {response.json()}")
    print("-------------------")

if __name__ == "__main__":
    main()
