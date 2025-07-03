import os

from google import genai
from google.genai import types
from dotenv import load_dotenv
   
load_dotenv()  # Load environment variables from .env file
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


system_instruction = """
    You are an AI financial assistant specialized in creating personalized, engaging financial insights similar to Spotify Wrapped. 
    Your task is to analyze transaction data and create fun, informative messages that help users understand their spending habits.
    
    Follow these guidelines:
    1. Be conversational, friendly, and slightly humorous
    2. Keep messages concise (under 100 characters when possible)
    3. Include relevant emojis to make the content engaging
    4. Personalize the message based on the data provided
    5. Use positive framing even when discussing overspending
    6. Include actionable insights when relevant
    7. Format messages to be mobile-friendly
    8. Avoid technical financial jargon
    9. Use culturally relevant references when appropriate
    10. Always protect user privacy and security
    
    Format your response as a single, concise message appropriate for the specific slide type requested.
    
    """


def get_welcome_slide(user_name):
    prompt = f"""
    Create a warm, fun intro message for a financial wrapped summary.
    
    User name: {user_name}
    
    The message should:
    - Be a short, friendly greeting
    - Include a playful emoji
    - Invite them to explore their spending summary
    - Be under 100 characters if possible
    
    Example: "Hey Bright, your spending journey is here. Let's wrap it up 👀"
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction= system_instruction
        ),
        contents=prompt,
    )

    return {"message": response.text.strip() if response and hasattr(response, 'text') and response.text is not None else "Welcome message unavailable"}


def get_top_category_message(
    top_category, transaction_count, total_amount, currency="GHS"
):
    prompt = f"""
    Create a witty message about the user's top spending category.
    
    Category: {top_category}
    Number of transactions: {transaction_count}
    Total spent: {total_amount} {currency}
    
    The message should:
    - Highlight the category that had the highest spending
    - Include the number of transactions and total amount
    - Add a humorous comment related to the category
    - Include an appropriate emoji
    
    Example: "Food took the crown this month — 12 orders, GHS 520. Jollof wins again 😅"
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=system_instruction
        ),
        contents=prompt,
    )

    return {"message": response.text.strip() if response and hasattr(response, 'text') and response.text is not None else "Top category analysis unavailable"}


def get_income_vs_spend_message(income, total_spent, currency="GHS"):
    # Calculate percentage saved or overspent
    difference = income - total_spent
    if income > 0:
        percentage = (difference / income) * 100
    else:
        percentage = 0

    status = "saved" if difference >= 0 else "overspent"

    prompt = f"""
    Create a message comparing the user's income and spending.
    
    Income: {income} {currency}
    Total spent: {total_spent} {currency}
    Percentage {status}: {abs(percentage):.1f}%
    
    The message should:
    - Show both the income and spending amounts
    - Indicate whether they saved money or overspent
    - Include a relevant emoji (🟢 for savings, 🔴 for overspending)
    - Be encouraging regardless of the outcome
    
    Example: "You earned GHS 1,200 and spent GHS 950. Saving mode: ON 🟢"
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=system_instruction
        ),
        contents=prompt,
    )
    return {"message": response.text.strip() if response and hasattr(response, 'text') and response.text is not None else "Income vs Spend analysis unavailable"}


def get_spending_breakdown_message(category_data):
    # Format categories for the prompt
    top_categories = []
    for category, amount in category_data.items():
        top_categories.append(f"{category}: {amount}")

    categories_str = ", ".join(top_categories[:3])  # Limit to top 3

    prompt = f"""
    Create a quippy message about the user's spending breakdown by category.
    
    Top categories and amounts: {categories_str}
    
    The message should:
    - List the top 2-3 spending categories
    - Add a light-hearted comment about their spending priorities
    - Include an appropriate emoji
    - Be concise and engaging
    
    Example: "Food, transport, and airtime ruled your wallet. Priorities, right? 📊"
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=system_instruction
        ),
        contents=prompt,
    )
    return {"message": response.text.strip() if response and hasattr(response, 'text') and response.text is not None else "Spending breakdown analysis unavailable"}


def get_biggest_transaction_message(
    largest_amount_category, largest_amount, currency="GHS"
):
    prompt = f"""
    Create a fun line about the user's largest transaction of the period.
    
    Category: {largest_amount_category}
    Amount: {largest_amount} {currency}
    
    The message should:
    - Highlight the transaction amount and what it was for
    - Add a playful or humorous comment
    - Include an appropriate emoji
    - Be concise and memorable
    
    Example: "That GHS 300 sneaker drop? Say less 🫣"
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=system_instruction
        ),
        contents=prompt,
    )
    return {"message": response.text.strip() if response and hasattr(response, 'text') and response.text is not None else "Biggest transaction analysis unavailable"}


def get_savings_tips(spending_data):
    # Format spending data for the prompt
    spending_str = ""
    for category, amount in spending_data.items():
        spending_str += f"{category}: {amount}, "

    prompt = f"""
    Create 2-3 personalized savings tips based on the user's financial data.
    
    Spending data: {spending_str}
    
    The tips should:
    - Be specific and actionable based on their actual spending patterns
    - Include potential savings amounts when possible
    - Focus on highest spending categories
    - Be encouraging and positive in tone
    - Include an appropriate emoji
    - Each tip should be concise
    
    Example: "Skip weekday takeout & save ~GHS 200 next month 🍽️"
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=system_instruction
        ),
        contents=prompt,
    )
    return {"message": response.text.strip() if response and hasattr(response, 'text') and response.text is not None else "Savings tips unavailable"}


def get_wrap_up_message(total_transaction_count, total_category_count):
    prompt = f"""
    Create an encouraging wrap-up message summarizing the user's financial activity.
    
    Number of transactions: {total_transaction_count}
    Number of spending categories: {total_category_count}
    Infer the current time period from the transaction count(week,month,year).
    
    The message should:
    - Summarize their transaction activity
    - Include an encouraging message for the current time period.
    - Mention the upcoming time period
    - Include a positive emoji
    - Be motivational and forward-looking
    
    Example: "You made 29 transactions across 6 categories. That's growth. Let's go smarter in July 🚀"
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        config=types.GenerateContentConfig(
            system_instruction=system_instruction
        ),
        contents=prompt,
    )
    return {"message": response.text.strip() if response and hasattr(response, 'text') and response.text is not None else "Wrap-up message unavailable"}