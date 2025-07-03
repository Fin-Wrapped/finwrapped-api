# from django.urls import path

# from . import views

# urlpatterns = [
#     path("api/wrapped/welcome/", views.welcome_slide_view, name="welcome_slide"),
#     path("api/wrapped/top-category/", views.top_category_view, name="top_category"),
#     path(
#         "api/wrapped/income-vs-spend/",
#         views.income_vs_spend_view,
#         name="income_vs_spend",
#     ),
#     path(
#         "api/wrapped/spending-breakdown/",
#         views.spending_breakdown_view,
#         name="spending_breakdown",
#     ),
#     path(
#         "api/wrapped/biggest-transaction/",
#         views.biggest_transaction_view,
#         name="biggest_transaction",
#     ),
#     path("api/wrapped/savings-tips/", views.savings_tips_view, name="savings_tips"),
#     path("api/wrapped/wrap-up/", views.wrap_up_view, name="wrap_up"),
# ]
from django.urls import path
from . import views

urlpatterns = [
    path("wrapped/welcome/", views.welcome_slide_view, name="welcome_slide"),
    path("wrapped/top-category/", views.top_category_view, name="top_category"),
    path(
        "wrapped/income-vs-spend/",
        views.income_vs_spend_view,
        name="income_vs_spend",
    ),
    path(
        "wrapped/spending-breakdown/",
        views.spending_breakdown_view,
        name="spending_breakdown",
    ),
    path(
        "wrapped/biggest-transaction/",
        views.biggest_transaction_view,
        name="biggest_transaction",
    ),
    path("wrapped/savings-tips/", views.savings_tips_view, name="savings_tips"),
    path("wrapped/wrap-up/", views.wrap_up_view, name="wrap_up"),
]