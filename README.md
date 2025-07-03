# Fin-Wrapped API

A Django microservice that delivers AI-generated financial summaries and insights using Google’s Gemini API.

## Overview

FinWrapped API is a backend service that generates personalized financial insights, summaries, and recommendations based on user transaction data. It leverages Google's Gemini AI to create human-like, engaging financial content for each user.

## Features

- **Personalized Welcome Messages**: Greet users with personalized financial journey intros.
- **Top Spending Category Analysis**: Identify and provide insights on users' top spending categories.
- **Income vs Spending Comparison**: Compare user income against their spending habits.
- **Spending Breakdown**: Analyze spending patterns across different categories.
- **Largest Transaction Insights**: Highlight notable large transactions.
- **Smart Savings Tips**: Generate personalized savings recommendations based on spending patterns.
- **Financial Journey Wrap-up**: Summarize users' financial activity with encouraging messages.

## Technologies Used

- **Django**: Web framework.
- **Google Generative AI**: AI-powered content generation.
- **RESTful API**: JSON endpoints for frontend integration.

## API Endpoints

| Endpoint                          | Method | Description                          | Required Data                                                                 |
|-----------------------------------|--------|--------------------------------------|-------------------------------------------------------------------------------|
| `/api/wrapped/welcome/`           | POST   | Generate welcome message             | `{"user_name": "John"}`                                                      |
| `/api/wrapped/top-category/`      | POST   | Analyze top spending category        | `{"top_category": "Food", "transaction_count": 15, "total_amount": 500, "currency": "GHS"}` |
| `/api/wrapped/income-vs-spend/`   | POST   | Compare income vs spending           | `{"income": 2000, "total_spent": 1500, "currency": "GHS"}`                   |
| `/api/wrapped/spending-breakdown/`| POST   | Analyze spending by category         | `{"category_data": {"Food": 500, "Transportation": 300}}`                    |
| `/api/wrapped/biggest-transaction/`| POST  | Highlight largest transaction        | `{"largest_amount_category": "Electronics", "largest_amount": 850, "currency": "GHS"}` |
| `/api/wrapped/savings-tips/`      | POST   | Generate savings recommendations     | `{"spending_data": {"Food": 500, "Entertainment": 200}}`                     |
| `/api/wrapped/wrap-up/`           | POST   | Provide financial summary            | `{"total_transaction_count": 45, "total_category_count": 6}`                 |

## Getting Started

### Prerequisites

- Python 3.9+
- Django 4.2+
- Google Generative AI API key

### Installation

1. Clone the repository:
    ```bash
    git clone https://github.com/Fin-Wrapped/finwrapped-api.git
    cd finwrapped-api
    ```

2. Create and activate a virtual environment:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

4. Create a `.env` file and configure:
GEMINI_API_KEY=your-api-key
SECRET_KEY=your-django-secret
DEBUG=True
ALLOWED_HOSTS=*

6. Run migrations (no DB used, but Django expects this)
```bash
python manage.py migrate
```

8. Run migrations:
    ```bash
    python manage.py migrate
    ```

9. Start the development server:
    ```bash
    python manage.py runserver
    ```

## Environment Variables

| Variable              | Description                                | Required |
|-----------------------|--------------------------------------------|----------|
| `GEMINI_API_KEY`      | Google Generative AI API key               | Yes      |
| `SECRET_KEY`          | Django secret key                          | Yes      |
| `DEBUG`               | Debug mode (set to `False` in production)  | Yes      |
| `ALLOWED_HOSTS`       | Comma-separated list of allowed hosts      | Yes (in production) |
| `CORS_ALLOWED_ORIGINS`| Optional in development; recommended in production for security | No |

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository.
2. Create your feature branch:
    ```bash
    git checkout -b feature/your-feature-name
    ```
3. Commit your changes:
    ```bash
    git commit -m 'feature: description'
    ```
4. Push to the branch:
    ```bash
    git push origin feature/your-feature-name
    ```
5. Open a Pull Request.

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

Quick Test (cURL)

```bash
curl -X POST https://finwrapped-api.onrender.com/api/wrapped/welcome/ \
     -H "Content-Type: application/json" \
     -d '{"user_name": "John"}'

curl -X POST https://finwrapped-api.onrender.com/api/wrapped/top-category/ \
     -H "Content-Type: application/json" \
     -d '{"top_category": "Food", "transaction_count": 15, "total_amount": 500, "currency": "GHS"}'

curl -X POST https://finwrapped-api.onrender.com/api/wrapped/income-vs-spend/ \
     -H "Content-Type: application/json" \
     -d '{"income": 2000, "total_spent": 1500, "currency": "GHS"}'

curl -X POST https://finwrapped-api.onrender.com/api/wrapped/spending-breakdown/ \
     -H "Content-Type: application/json" \
     -d '{"category_data": {"Food": 500, "Transportation": 300, "Entertainment": 200, "Utilities": 400}}'

curl -X POST https://finwrapped-api.onrender.com/api/wrapped/biggest-transaction/ \
     -H "Content-Type: application/json" \
     -d '{"largest_amount_category": "Electronics", "largest_amount": 850, "currency": "GHS"}'

curl -X POST https://finwrapped-api.onrender.com/api/wrapped/wrap-up/ \
     -H "Content-Type: application/json" \
     -d '{"total_transaction_count": 45, "total_category_count": 6}'
```
To test locally, run this command from the root directory (finwrapped-api/)

```bash
python scripts/test_api.py
```  
