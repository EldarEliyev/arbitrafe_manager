from django.shortcuts import render, redirect 
from .models import ArbitrageOpportunity
from .bot import CryptoBot

def dashboard(request):
    opportunities = ArbitrageOpportunity.objects.all().order_by('-profit_percentage')
    return render(request,  'tracker/index.html',  {'opportunities':  opportunities})

def check_market(request):
    symbols = ['BTC/USDT',  'ETH/USDT',  'SOL/USDT']

    ArbitrageOpportunity.objects.all().delete()

    bot = CryptoBot()
    for sym in symbols:
        results = bot.get_prices(sym)
        for res in results:
            ArbitrageOpportunity.objects.create(
                symbol=res['symbol'],
                exchange_buy=res['buy_ex'],
                exchange_sell=res['sell_ex'],
                buy_price=res['buy_p'],
                sell_price=res['sell_p'],
                profit_percentage=res['profit']
            )

    return redirect('home')


