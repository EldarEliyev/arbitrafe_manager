from django.db import models


class ArbitrageOpportunity(models.Model):
    symbol = models.CharField(max_length=20)
    exchange_buy = models.CharField(max_length=50)
    exchange_sell  = models.CharField(max_length=50)
    buy_price = models.FloatField()
    sell_price = models.FloatField()
    profit_percentage = models.FloatField()
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.symbol}: {self.exchange_buy} -> {self.exchange_sell}"
    
    