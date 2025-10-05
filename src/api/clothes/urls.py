from django.urls import path

from .views import handle_hat, index

urlpatterns = [
    path('', index),
    path('hat/', handle_hat),
    path('hat/<int:hat_id>/', handle_hat)
]
