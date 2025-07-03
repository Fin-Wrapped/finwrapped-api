import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_POST

from .functions import (
    get_biggest_transaction_message,
    get_income_vs_spend_message,
    get_savings_tips,
    get_spending_breakdown_message,
    get_top_category_message,
    get_welcome_slide,
    get_wrap_up_message,
)


@csrf_exempt
@require_POST
def welcome_slide_view(request):
    data = json.loads(request.body)
    user_name = data.get("user_name")
    return JsonResponse(get_welcome_slide(user_name))


@csrf_exempt
@require_POST
def top_category_view(request):
    data = json.loads(request.body)
    top_category = data.get("top_category")
    transaction_count = data.get("transaction_count")
    total_amount = data.get("total_amount")
    currency = data.get("currency", "GHS")
    return JsonResponse(
        get_top_category_message(
            top_category, transaction_count, total_amount, currency
        )
    )


@csrf_exempt
@require_POST
def income_vs_spend_view(request):
    data = json.loads(request.body)
    income = data.get("income")
    total_spent = data.get("total_spent")
    currency = data.get("currency", "GHS")
    return JsonResponse(get_income_vs_spend_message(income, total_spent, currency))


@csrf_exempt
@require_POST
def spending_breakdown_view(request):
    data = json.loads(request.body)
    category_data = data.get("category_data", {})
    return JsonResponse(get_spending_breakdown_message(category_data))


@csrf_exempt
@require_POST
def biggest_transaction_view(request):
    data = json.loads(request.body)
    largest_amount_category = data.get("largest_amount_category")
    largest_amount = data.get("largest_amount")
    currency = data.get("currency", "GHS")
    return JsonResponse(
        get_biggest_transaction_message(
            largest_amount_category, largest_amount, currency
        )
    )


@csrf_exempt
@require_POST
def savings_tips_view(request):
    data = json.loads(request.body)
    spending_data = data.get("spending_data", {})
    return JsonResponse(get_savings_tips(spending_data))


@csrf_exempt
@require_POST
def wrap_up_view(request):
    data = json.loads(request.body)
    total_transaction_count = data.get("total_transaction_count")
    total_category_count = data.get("total_category_count")
    return JsonResponse(
        get_wrap_up_message(total_transaction_count, total_category_count)
    )
