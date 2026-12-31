import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .functions import client, generate_wrapped_slides
from .wallet import TalkFailed, read_request, write_talk


@csrf_exempt
@require_POST
def generate_wrapped_view(request):
    """
    Generate all wrapped slides from transaction data

    Expected input:
    {
        "transactions": [
            {
                "name": "KFC",
                "category": "Food",
                "date": "2024-01-15",
                "amount": 25.50,
                "timestamp": "2024-01-15T14:30:00Z",
                "messageId": "txn_123"
            },
            ...
        ],
        "user_name": "John" (optional)
    }
    """
    try:
        data = json.loads(request.body)
        transactions = data.get("transactions", [])
        user_name = data.get("user_name", "User")

        if not transactions:
            return JsonResponse(
                {"error": "transactions field is required and cannot be empty"},
                status=400,
            )

        # Generate wrapped slides
        wrapped_data = generate_wrapped_slides(transactions, user_name)

        return JsonResponse(wrapped_data)

    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)
    except ValueError as e:
        return JsonResponse({"error": str(e)}, status=400)
    except Exception:
        return JsonResponse({"error": "Internal server error"}, status=500)


@csrf_exempt
@require_POST
def wallet_talk_view(request):
    """
    Write what someone's wallet says to them about a period

    Expected input:
    {
        "period": "day" | "week" | "month" | "year",
        "notes": [{"id": "regular", "fact": "Went to Campus Waakye 4 times"}],
        "said_before": ["..."] (optional),
        "is_first": true (optional),
        "has_name": true (optional, allows {name} in the talk)
    }

    Answers 502 when there is no usable talk, so the app can use its own words.
    """
    try:
        notes = read_request(json.loads(request.body))
    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON"}, status=400)
    except ValueError as e:
        return JsonResponse({"error": str(e)}, status=400)
    try:
        return JsonResponse(write_talk(client, notes))
    except TalkFailed as e:
        print(f"No wallet talk: {e}")
        return JsonResponse({"error": "No talk available"}, status=502)
