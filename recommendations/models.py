from django.db import models


class Recommendation(models.Model):

    STATUS_CHOICES = [
        ('ACTIVE', 'ACTIVE'),
        ('TARGET_HIT', 'TARGET_HIT'),
        ('STOPLOSS_HIT', 'STOPLOSS_HIT'),
        ('PROFIT_BOOKED', 'PROFIT_BOOKED'),
        ('LOSS_BOOKED', 'LOSS_BOOKED'),
        ('EXPIRED', 'EXPIRED'),
    ]

    recommendation_id = models.CharField(max_length=100, unique=True)

    timestamp = models.DateTimeField()

    symbol = models.CharField(max_length=100)

    instrument = models.CharField(max_length=50)

    exchange = models.CharField(max_length=20)

    action = models.CharField(max_length=10)

    entry_price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    target_price = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    stop_loss = models.DecimalField(
        max_digits=12,
        decimal_places=2
    )

    quantity = models.IntegerField()

    confidence_score = models.FloatField()

    strategy = models.CharField(
        max_length=200
    )

    risk_reward_ratio = models.FloatField()

    validity = models.CharField(
        max_length=50
    )

    reason = models.JSONField(
        default=list
    )

    status = models.CharField(
        max_length=30,
        choices=STATUS_CHOICES,
        default='ACTIVE'
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.symbol} - {self.status}"