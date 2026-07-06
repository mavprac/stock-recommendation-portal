from django.contrib import admin
from .models import Recommendation


@admin.register(Recommendation)
class RecommendationAdmin(admin.ModelAdmin):

    list_display = (
        'symbol',
        'instrument',
        'action',
        'entry_price',
        'target_price',
        'status'
    )

    search_fields = (
        'symbol',
        'recommendation_id'
    )

    list_filter = (
        'instrument',
        'status'
    )