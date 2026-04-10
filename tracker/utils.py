import requests

def send_telegram_msg(message):
    # Sənin bot tokenin
    token = "8107065857:AAEnGYAyqn90sOvPib4Wx-xOeas2o3LuoKA"
    # Şəkildə gördüyümüz rəqəmi bura yazırıq
    chat_id = "5381368833" 
    
    url = f"https://api.telegram.org/bot{token}/sendMessage"
    payload = {
        "chat_id": chat_id,
        "text": message,
        "parse_mode": "HTML"
    }
    
    try:
        requests.post(url, data=payload)
    except Exception as e:
        print(f"Telegram xətası: {e}")