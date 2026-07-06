from django.urls import path

from .views import (
    dashboard,
    receive_recommendation,
    equity_live,
    equity_closed_today,
    equity_history
)

urlpatterns = [

    path('', dashboard, name='dashboard'),

    path(
        'equity/live/',
        equity_live,
        name='equity_live'
    ),

    path(
        'equity/closed-today/',
        equity_closed_today,
        name='equity_closed_today'
    ),

    path(
        'equity/history/',
        equity_history,
        name='equity_history'
    ),

    path(
        'api/recommendation/',
        receive_recommendation,
        name='receive_recommendation'
    ),
]