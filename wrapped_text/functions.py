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
    
    # Calculate appropriate number of slides based on transaction count
    transaction_count = len(validated_transactions)
    if transaction_count <= 3:
        target_slides = 3  # welcome, one insight, wrap_up
    elif transaction_count <= 5:
        target_slides = 5  # welcome, 3 insights, wrap_up
    elif transaction_count <= 10:
        target_slides = 7  # welcome, 5 insights, wrap_up
    else:
        target_slides = 10  # welcome, 8 insights, wrap_up

    system_instruction = f"""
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
    11. IMPORTANT: Generate exactly {target_slides} slides - no more, no less

    You must return ONLY a valid JSON object with exactly {target_slides} slides. Each slide should have a "title" and "message" field.

    Slide generation rules based on transaction count:
    - For 1-3 transactions: Generate 3 slides (welcome, one key insight, wrap_up)
    - For 4-5 transactions: Generate 5 slides (welcome, 3 insights, wrap_up)
    - For 6-10 transactions: Generate 7 slides (welcome, 5 insights, wrap_up)
    - For 11+ transactions: Generate 10 slides (welcome, 8 insights, wrap_up)
    
    Always include:
    1. "welcome" - Always first slide
    2. "wrap_up" - Always last slide
    
    For the middle slides, prioritize based on available data:
    - With few transactions: Focus on total spending, biggest transaction, or simple category breakdown
    - With more transactions: Include top_category, biggest_transaction, savings_tips, and creative insights
    
    For creative middle slides (when you have enough transactions), choose from:
    - Spending streaks
    - Merchant loyalty
    - Time-based patterns (weekend vs weekday spending)
    - Category comparisons
    - Seasonal trends
    - Payment frequency patterns
    - Any other interesting insights
    
    Order: welcome first, wrap_up last, arrange middle slides logically.
    
    Return format:
    {{
        "slides": [
            {{"title": "welcome", "message": "Hey [name]! Ready to unwrap your spending story? 🎁"}},
            {{"title": "insight_1", "message": "..."}},
            ... (exactly {target_slides - 2} middle slides)
            {{"title": "wrap_up", "message": "Summary message 🚀"}}
        ]
    }}
    """

    prompt = f"""
    Analyze these transactions and create exactly {target_slides} engaging financial wrapped slides:

    User name: {user_name}
    Transaction count: {transaction_count}
    Target slides: {target_slides}
    Transaction data:
    {transactions_json}

    Create exactly {target_slides} slides with insights appropriate for {transaction_count} transactions.
    Make them personal, fun, and informative based on the ACTUAL data provided.
    
    Remember:
    - Start with welcome slide
    - End with wrap_up slide
    - Generate exactly {target_slides - 2} middle slides with insights
    - Only mention patterns that actually exist in the data
    - Keep messages concise and engaging
    - Use appropriate emojis
    - DO NOT create more slides than specified
    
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
    
    # Generate slides proportional to transaction count
    slides = [
        {
            "title": "welcome",
            "message": f"Hey {user_name}! Ready to see your spending story? 🎁",
        }
    ]
    
    # Add middle slides based on transaction count
    if transaction_count <= 3:
        slides.append({
            "title": "total_spending",
            "message": f"Total spent: GHS {total_amount:.0f} across {transaction_count} transactions! 💳",
        })
    elif transaction_count <= 5:
        slides.extend([
            {
                "title": "top_category",
                "message": f"{top_category[0]} took the crown — GHS {top_category[1]:.0f} spent! 👑",
            },
            {
                "title": "biggest_transaction",
                "message": f"Your biggest splurge: GHS {biggest_transaction['amount']:.0f} on {biggest_transaction['category']} 💸",
            },
            {
                "title": "total_spending",
                "message": f"Total spent: GHS {total_amount:.0f}. Every cedi tells a story! 📊",
            },
        ])
    elif transaction_count <= 10:
        slides.extend([
            {
                "title": "top_category",
                "message": f"{top_category[0]} took the crown — GHS {top_category[1]:.0f} spent! 👑",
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
        ])
    else:
        slides.extend([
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
        ])
    
    # Always end with wrap_up
    slides.append({
        "title": "wrap_up",
        "message": f"{transaction_count} transactions done. Ready for smarter spending ahead? 🚀",
    })

    return {"slides": slides}
