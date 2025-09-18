# Fin-Wrapped API

A Django microservice that delivers AI-generated financial summaries and insights using Google’s Gemini API.

## Overview

FinWrapped API is a backend service that generates personalized financial insights, summaries, and recommendations based on user transaction data. It leverages Google's Gemini AI to create human-like, engaging financial content similar to "Spotify Wrapped" but for personal finances.

## Features

- **Dynamic Slide Generation**: Creates 10 personalized financial slides from raw transaction data
- **AI-Powered Insights**: Uses Google Gemini to analyze spending patterns and generate engaging messages
- **Required Slides**: Always includes welcome, top category, biggest transaction, savings tips, and wrap-up slides
- **Creative Content**: AI generates 5 additional slides based on discovered patterns (spending streaks, merchant loyalty, time-based patterns, etc.)
- **Transaction Validation**: Robust validation of transaction data with clear error messages
- **Fallback System**: Generates basic analytics-based slides if AI service fails
- **Mobile-Friendly**: Concise messages optimized for mobile viewing

## Technologies Used

- **Django**: Web framework
- **Google Generative AI (Gemini)**: AI-powered content generation
- **RESTful API**: JSON endpoints for frontend integration
- **Transaction Analytics**: Built-in spending pattern analysis

## API Endpoints

### Single Unified Endpoint

| Endpoint                 | Method | Description                         | Request Data                          |
| ------------------------ | ------ | ----------------------------------- | ------------------------------------- |
| `/api/wrapped/generate/` | POST   | Generate complete financial wrapped | Transaction list + optional user name |

### Request Format

```json
{
  "transactions": [
    {
      "name": "KFC",
      "category": "Food",
      "date": "2024-01-15",
      "amount": 25.5,
      "timestamp": "2024-01-15T14:30:00Z",
      "messageId": "txn_123"
    },
    {
      "name": "Uber",
      "category": "Transportation",
      "date": "2024-01-16",
      "amount": 15.0,
      "timestamp": "2024-01-16T09:30:00Z",
      "messageId": "txn_124"
    }
  ],
  "user_name": "John"
}
```

### Response Format

```json
{
  "slides": [
    {
      "title": "welcome",
      "message": "Hey John! Ready to unwrap your spending story? 🎁"
    },
    {
      "title": "top_category",
      "message": "Food ruled your wallet this month — 12 orders, GHS 520! 🍽️"
    },
    {
      "title": "spending_streak",
      "message": "You had a 5-day food delivery streak! Consistency is key 📱"
    },
    {
      "title": "biggest_transaction",
      "message": "That GHS 300 sneaker drop? Say less 🫣"
    },
    {
      "title": "weekend_warrior",
      "message": "Weekends = 40% of your spending. Living your best life! 🎉"
    },
    {
      "title": "merchant_loyalty",
      "message": "KFC saw you 8 times this month. They know your order! 🍗"
    },
    {
      "title": "category_diversity",
      "message": "You shopped across 6 categories. Balanced spender! 🌈"
    },
    {
      "title": "payment_pattern",
      "message": "Tuesday is your spending day — 25% of transactions! 📅"
    },
    {
      "title": "savings_tips",
      "message": "Skip weekday takeout & save ~GHS 200 next month 🍽️"
    },
    {
      "title": "wrap_up",
      "message": "29 transactions across 6 categories. Ready for smarter spending? 🚀"
    }
  ]
}
```

## Transaction Data Model

Each transaction must include:

| Field       | Type   | Description                              | Required |
| ----------- | ------ | ---------------------------------------- | -------- |
| `name`      | String | Merchant name or transaction description | Yes      |
| `category`  | String | Category of the transaction              | Yes      |
| `date`      | String | Date of the transaction                  | Yes      |
| `amount`    | Number | Transaction amount (must be positive)    | Yes      |
| `timestamp` | String | ISO timestamp of the transaction         | Yes      |
| `messageId` | String | Unique identifier for the transaction    | Yes      |

## How It Works

The API analyzes your transaction data to create 10 personalized slides:

### Required Slides (Always Included)

1. **Welcome** - Personalized greeting to start the journey
2. **Top Category** - Your highest spending category with insights
3. **Biggest Transaction** - Highlights your largest purchase
4. **Savings Tips** - Personalized recommendations based on your spending
5. **Wrap Up** - Encouraging summary of your financial activity

### AI-Generated Creative Slides (5 Additional)

The AI discovers patterns in your data to create unique slides such as:

- **Spending Streaks** - Days with consecutive transactions
- **Merchant Loyalty** - Frequently visited merchants
- **Weekend Warrior** - Weekend vs weekday spending patterns
- **Category Diversity** - Variety in spending categories
- **Payment Patterns** - Day-of-week or time-based spending habits
- **Seasonal Trends** - Monthly or weekly spending variations
- **Budget Behavior** - Spending consistency patterns

### Fallback System

If the AI service is unavailable, the system generates basic analytics-based slides to ensure the API always returns meaningful insights.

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

   ```
   GEMINI_API_KEY=your-api-key
   SECRET_KEY=your-django-secret
   DEBUG=True
   ALLOWED_HOSTS=*
   ```

5. Run migrations:

   ```bash
   python manage.py migrate
   ```

6. Start the development server:
   ```bash
   python manage.py runserver
   ```

## Environment Variables

| Variable               | Description                                                     | Required            |
| ---------------------- | --------------------------------------------------------------- | ------------------- |
| `GEMINI_API_KEY`       | Google Generative AI API key                                    | Yes                 |
| `SECRET_KEY`           | Django secret key                                               | Yes                 |
| `DEBUG`                | Debug mode (set to `False` in production)                       | Yes                 |
| `ALLOWED_HOSTS`        | Comma-separated list of allowed hosts                           | Yes (in production) |
| `CORS_ALLOWED_ORIGINS` | Optional in development; recommended in production for security | No                  |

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

## Quick Test (cURL)

Test the unified endpoint with sample transaction data:

```bash
curl -X POST https://finwrapped-api.onrender.com/api/wrapped/generate/ \
     -H "Content-Type: application/json" \
     -d '{
       "transactions": [
         {
           "name": "KFC",
           "category": "Food",
           "date": "2024-01-15",
           "amount": 25.50,
           "timestamp": "2024-01-15T14:30:00Z",
           "messageId": "txn_123"
         },
         {
           "name": "Uber",
           "category": "Transportation",
           "date": "2024-01-16",
           "amount": 15.00,
           "timestamp": "2024-01-16T09:30:00Z",
           "messageId": "txn_124"
         },
         {
           "name": "Shoprite",
           "category": "Food",
           "date": "2024-01-17",
           "amount": 45.75,
           "timestamp": "2024-01-17T18:45:00Z",
           "messageId": "txn_125"
         }
       ],
       "user_name": "John"
     }'
```

### Local Testing

To test locally, run this command from the root directory:

```bash
python scripts/test_api.py
```

This will test the `/api/wrapped/generate/` endpoint with sample transaction data and display all generated slides.
