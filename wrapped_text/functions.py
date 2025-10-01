import json
import os
from typing import Any, Dict, List

from dotenv import load_dotenv
from google import genai
from google.genai import types

from .serializers import TransactionValidator

load_dotenv()  # Load environment variables from .env file
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def generate_wrapped_slides(
    transactions: List[Dict[str, Any]], user_name: str = "User"
) -> Dict[str, Any]:
    """
    Generate all wrapped slides from raw transaction data

    Args:
        transactions: List of transaction dictionaries
        user_name: Name of the user (optional)

    Returns:
        Dictionary containing all slide data with titles and messages
    """

    validated_transactions = TransactionValidator.validate_transactions(transactions)

    # Convert transactions to JSON string for the AI prompt
    transactions_json = json.dumps(validated_transactions, indent=2)

    system_instruction = """
    You are an AI financial assistant specialized in creating personalized, engaging financial insights similar to Spotify Wrapped. 
    Your task is to analyze transaction data and create fun, informative messages that help users understand their spending habits.
    
    Follow these guidelines:
    1. Be conversational, friendly, and slightly humorous
    2. Keep messages concise (under 150 characters when possible)
    3. Include relevant emojis to make the content engaging
    4. Personalize the message based on the data provided
    5. Use positive framing even when discussing overspending
    6. Include actionable insights when relevant
    7. Format messages to be mobile-friendly
    8. Avoid technical financial jargon
    9. Use culturally relevant references when appropriate
    10. Always protect user privacy and security

    You must return ONLY a valid JSON object with between 5 and 10 slides. Each slide should have a "title" and "message" field.

    Required slides (must be included):
    1. "welcome" - Always first slide
    2. "top_category" - Category with highest spending
    3. "biggest_transaction" - Largest single transaction
    4. "savings_tips" - Personalized savings advice
    5. "wrap_up" - Always last slide
    
    The remaining 5 slides should be creative and based on the transaction patterns you discover:
    - Spending streaks
    - Merchant loyalty
    - Time-based patterns (weekend vs weekday spending)
    - Category comparisons
    - Seasonal trends
    - Payment frequency patterns
    - Any other interesting insights
    
    Order: welcome first, wrap_up last, randomize the middle 8 slides for variety.
    
    Return format:
    {
        "slides": [
            {"title": "welcome", "message": "Hey [name]! Ready to unwrap your spending story? 🎁"},
            {"title": "top_category", "message": "Food ruled your wallet this month — 15 orders, GHS 520! 🍽️"},
            ... (8 more creative slides)
            {"title": "wrap_up", "message": "45 transactions across 8 categories. You're getting smarter! 🚀"}
        ]
    }
    """

    prompt = f"""
    Analyze these transactions and create between 5 and 10 engaging financial wrapped slides:

    User name: {user_name}
    Transaction data:
    {transactions_json}

    Create between 5 and 10 slides with creative insights. Make them personal, fun, and informative.
    Focus on patterns, habits, and actionable insights from the actual transaction data.
    
    Remember:
    - Start with welcome slide
    - End with wrap_up slide  
    - Include the 3 required middle slides (top_category, biggest_transaction, savings_tips)
    - Add 5 creative slides based on the data patterns
    - Randomize the order of the middle 8 slides
    - Keep messages concise and engaging
    - Use appropriate emojis
    
    Return only the JSON object as specified in the system instruction.
    """

    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            config=types.GenerateContentConfig(
                system_instruction=system_instruction,
                response_mime_type="application/json",
            ),
            contents=prompt,
        )

        if response and hasattr(response, "text") and response.text:
            slides_data = json.loads(response.text.strip())
            return slides_data
        else:
            # Fallback if AI fails
            return _generate_fallback_slides(validated_transactions, user_name)

    except Exception as e:
        print(f"Error generating slides: {e}")
        # Fallback if AI fails
        return _generate_fallback_slides(validated_transactions, user_name)


def _generate_fallback_slides(
    transactions: List[Dict[str, Any]], user_name: str
) -> Dict[str, Any]:
    """Generate basic slides if AI fails"""

    total_amount = sum(t["amount"] for t in transactions)
    transaction_count = len(transactions)

    category_totals = {}
    for t in transactions:
        category = t["category"]
        category_totals[category] = category_totals.get(category, 0) + t["amount"]

    top_category = (
        max(category_totals.items(), key=lambda x: x[1])
        if category_totals
        else ("Unknown", 0)
    )

    biggest_transaction = max(transactions, key=lambda x: x["amount"])

    return {
        "slides": [
            {
                "title": "welcome",
                "message": f"Hey {user_name}! Ready to see your spending story? 🎁",
            },
            {
                "title": "top_category",
                "message": f"{top_category[0]} took the crown — GHS {top_category[1]:.0f} spent! 👑",
            },
            {
                "title": "transaction_count",
                "message": f"You made {transaction_count} transactions this period. Busy wallet! 💳",
            },
            {
                "title": "biggest_transaction",
                "message": f"Your biggest splurge: GHS {biggest_transaction['amount']:.0f} on {biggest_transaction['category']} 💸",
            },
            {
                "title": "total_spending",
                "message": f"Total spent: GHS {total_amount:.0f}. Every cedi tells a story! 📊",
            },
            {
                "title": "category_variety",
                "message": f"You shopped across {len(category_totals)} categories. Diverse taste! 🌈",
            },
            {
                "title": "average_transaction",
                "message": f"Average transaction: GHS {total_amount / transaction_count:.0f}. Steady spender! ⚖️",
            },
            {
                "title": "merchant_loyalty",
                "message": f"You visited {biggest_transaction['name']} for your biggest purchase! 🏪",
            },
            {
                "title": "savings_tips",
                "message": "Try the 50/30/20 rule: 50% needs, 30% wants, 20% savings! 💡",
            },
            {
                "title": "wrap_up",
                "message": f"{transaction_count} transactions done. Ready for smarter spending ahead? 🚀",
            },
        ]
    }
