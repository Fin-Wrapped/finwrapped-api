# Fin-Wrapped API

A Django microservice that delivers AI-generated financial summaries and insights using Google’s Gemini API.

## Overview

FinWrapped API is a backend service that generates personalized financial insights, summaries, and recommendations based on user transaction data. It leverages Google's Gemini AI to create human-like, engaging financial content similar to "Spotify Wrapped" but for personal finances.

## Features

- **Dynamic Slide Generation**: Creates 3-10 personalized financial slides based on transaction volume
- **Adaptive Content**: Adjusts number of slides based on available data (3 slides for minimal data, 10 for comprehensive data)
- **AI-Powered Insights**: Uses Google Gemini to analyze spending patterns and generate engaging messages
- **Smart Prioritization**: Focuses on most relevant insights based on transaction count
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

### The Wallet's Voice

`POST /api/wrapped/talk/` writes what someone's wallet says to them. The phone works out the facts and Gemini only finds the words, so no payment list or real names are needed.

```json
{
  "period": "week",
  "notes": [
    { "id": "total", "fact": "Total spent this week: GH₵ 448 in 8 payments." },
    { "id": "biggest", "fact": "Biggest payment: GH₵ 150 to {person1}, on Monday." }
  ],
  "said_before": ["My hinges hurt."],
  "is_first": false,
  "has_name": true
}
```

It answers with `lines` (each with `text`, `about`, `mood`, `replies`, `if_silent`) and a `quote` for the share card. A talk with a number that is not in the notes is written again once. If there is still nothing usable it answers `502`, and the app uses its own words.

It asks `gemini-3.5-flash-lite`, then `gemini-3.6-flash` if that stays busy or slow. Set `GEMINI_WALLET_MODELS` (separated by commas) to change them. The prompt is in `wrapped_text/wallet.py`.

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

The number of slides generated depends on the transaction count:

**For 1-3 transactions (3 slides):**
```json
{
  "slides": [
    {
      "title": "welcome",
      "message": "Hey John! Ready to unwrap your spending story? 🎁"
    },
    {
      "title": "total_spending",
      "message": "You spent GHS 86.25 across 3 transactions! 💳"
    },
    {
      "title": "wrap_up",
      "message": "3 transactions done. Ready for smarter spending ahead? 🚀"
    }
  ]
}
```

**For 4-5 transactions (5 slides):**
```json
{
  "slides": [
    {
      "title": "welcome",
      "message": "Hey John! Ready to unwrap your spending story? 🎁"
    },
    {
      "title": "top_category",
      "message": "Food ruled your wallet — GHS 71.25 spent! 🍽️"
    },
    {
      "title": "biggest_transaction",
      "message": "That GHS 45.75 at Shoprite? Treating yourself right! 💸"
    },
    {
      "title": "savings_tips",
      "message": "Try meal prepping on Sundays to save ~GHS 50/week! 🍱"
    },
    {
      "title": "wrap_up",
      "message": "5 transactions across 2 categories. Ready for smarter spending? 🚀"
    }
  ]
}
```

**For 6-10 transactions (7 slides):**
```json
{
  "slides": [
    {
      "title": "welcome",
      "message": "Hey John! Ready to unwrap your spending story? 🎁"
    },
    {
      "title": "top_category",
      "message": "Food ruled your wallet this period — GHS 320 spent! 🍽️"
    },
    {
      "title": "biggest_transaction",
      "message": "That GHS 150 shopping spree? We saw that 🫣"
    },
    {
      "title": "spending_streak",
      "message": "You had a 4-day spending streak! Consistency unlocked 📱"
    },
    {
      "title": "merchant_loyalty",
      "message": "KFC saw you 3 times. They probably know your order! 🍗"
    },
    {
      "title": "savings_tips",
      "message": "Cook at home 2x/week & save ~GHS 120 next month 🍽️"
    },
    {
      "title": "wrap_up",
      "message": "8 transactions across 4 categories. Ready for smarter spending? 🚀"
    }
  ]
}
```

**For 11+ transactions (10 slides):**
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

The API intelligently adapts its analysis based on the volume of transaction data:

### Slide Count Based on Transaction Volume

- **1-3 transactions**: Generates **3 slides** (welcome + 1 key insight + wrap_up)
- **4-5 transactions**: Generates **5 slides** (welcome + 3 insights + wrap_up)
- **6-10 transactions**: Generates **7 slides** (welcome + 5 insights + wrap_up)
- **11+ transactions**: Generates **10 slides** (welcome + 8 insights + wrap_up)

### Always Included Slides

1. **Welcome** - Personalized greeting (always first slide)
2. **Wrap Up** - Encouraging summary (always last slide)

### Middle Slides (Prioritized by Data Availability)

The AI generates middle slides based on what patterns exist in your data:

**For minimal data (1-3 transactions):**
- Total spending overview
- Simple category breakdown

**For moderate data (4-10 transactions):**
- Top spending category
- Biggest transaction
- Savings tips
- Category variety
- Average transaction size

**For comprehensive data (11+ transactions):**
- Top spending category
- Transaction frequency patterns
- Biggest transaction highlight
- Spending streaks
- Merchant loyalty
- Weekend vs weekday patterns
- Category diversity
- Day-of-week spending habits
- Personalized savings tips

### AI-Powered Pattern Discovery

The Gemini AI analyzes your transactions to find meaningful patterns such as:

- **Spending Streaks** - Consecutive days with transactions
- **Merchant Loyalty** - Frequently visited merchants
- **Weekend Warrior** - Weekend vs weekday spending patterns
- **Category Diversity** - Variety in spending categories
- **Payment Patterns** - Day-of-week or time-based spending habits
- **Seasonal Trends** - Temporal spending variations
- **Budget Behavior** - Spending consistency patterns

### Fallback System

If the AI service is unavailable, the system generates proportional analytics-based slides (3, 5, 7, or 10 slides depending on transaction count) to ensure the API always returns meaningful insights.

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
