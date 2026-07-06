from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import Recommendation

import json
from datetime import datetime
from django.db.models import Q
from django.utils import timezone


@login_required
def dashboard(request):

    live_equity = Recommendation.objects.filter(
        instrument='EQUITY',
        status='ACTIVE'
    ).count()

    live_fo = Recommendation.objects.filter(
        instrument='OPTIONS',
        status='ACTIVE'
    ).count()

    closed_calls = Recommendation.objects.exclude(
        status='ACTIVE'
    ).count()

    recommendations = Recommendation.objects.order_by(
        '-timestamp'
    )[:10]

    context = {
        'live_equity': live_equity,
        'live_fo': live_fo,
        'closed_calls': closed_calls,
        'recommendations': recommendations
    }

    return render(
        request,
        'dashboard.html',
        context
    )


@login_required
def equity_live(request):

    search = request.GET.get("search", "")

    calls = Recommendation.objects.filter(
        instrument="EQUITY",
        status="ACTIVE"
    )

    if search:
        calls = calls.filter(
            Q(symbol__icontains=search) |
            Q(strategy__icontains=search) |
            Q(recommendation_id__icontains=search)
        )

    calls = calls.order_by("-timestamp")

    return render(
        request,
        "equity_live.html",
        {
            "calls": calls,
            "search": search
        }
    )


@login_required
def equity_closed_today(request):

    today = timezone.localdate()

    calls = Recommendation.objects.filter(
        instrument="EQUITY"
    ).exclude(
        status="ACTIVE"
    ).filter(
        timestamp__date=today
    ).order_by("-timestamp")

    return render(
        request,
        "equity_closed_today.html",
        {
            "calls": calls
        }
    )


@login_required
def equity_history(request):

    search = request.GET.get("search", "")

    calls = Recommendation.objects.filter(
        instrument="EQUITY"
    )

    if search:
        calls = calls.filter(
            Q(symbol__icontains=search) |
            Q(strategy__icontains=search) |
            Q(recommendation_id__icontains=search)
        )

    calls = calls.order_by("-timestamp")

    return render(
        request,
        "equity_history.html",
        {
            "calls": calls,
            "search": search
        }
    )


@csrf_exempt
def receive_recommendation(request):

    if request.method != "POST":
        return JsonResponse(
            {
                "success": False,
                "message": "POST required"
            },
            status=400
        )

    try:

        data = json.loads(request.body)

        if Recommendation.objects.filter(
            recommendation_id=data["recommendation_id"]
        ).exists():

            return JsonResponse({
                "success": False,
                "message": "Already exists"
            })

        timestamp = datetime.fromisoformat(
            data["timestamp"].replace("Z", "+00:00")
        )

        Recommendation.objects.create(
            recommendation_id=data["recommendation_id"],
            timestamp=timestamp,
            symbol=data["symbol"],
            instrument=data["instrument"],
            exchange=data["exchange"],
            action=data["action"],
            entry_price=data["entry_price"],
            target_price=data["target_price"],
            stop_loss=data["stop_loss"],
            quantity=data["quantity"],
            confidence_score=data["confidence_score"],
            strategy=data["strategy"],
            risk_reward_ratio=data["risk_reward_ratio"],
            validity=data["validity"],
            reason=data["reason"],
            status=data["status"]
        )

        return JsonResponse({
            "success": True
        })

    except Exception as e:

        return JsonResponse(
            {
                "success": False,
                "error": str(e)
            },
            status=500
        )