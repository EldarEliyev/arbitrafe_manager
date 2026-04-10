import ccxt

class CryptoBot:
    @staticmethod
    def get_prices(symbol='BTC/USDT'):
        binance = ccxt.binance()
        kraken = ccxt.kraken()

        try:
            binance_ticker = binance.fetch_ticker(symbol)
            kraken_ticker = kraken.fetch_ticker(symbol)

            p1 = binance_ticker['last']
            p2 = kraken_ticker['last']

            opportunities = []

            if p1 != p2:
                buy_ex, sell_ex = ("Binance",  "Kraken") if p1 < p2 else ("Kraken",  "Binance")
                buy_p, sell_p = (p1, p2) if p1 < p2 else (p2, p1)

                diff = sell_p - buy_p
                profit_percent = (diff / buy_p) * 100 

                opportunities.append({
                    'symbol': symbol, 
                    'buy_ex': buy_ex,
                    'sell_ex': sell_ex,
                    'buy_p': buy_p,
                    'sell_p': sell_p,
                    'profit': round(profit_percent, 2)
                })

            return opportunities
        except Exception as e:
            print(f"Xeta: {e}")
            return []