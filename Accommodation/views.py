import datetime
from django.http import JsonResponse

ACCOMMODATIONS = [
    {"id": 1, "name": "ویلا کاج", "address": "رامسر", "price": 2500000},
    {"id": 2, "name": "سوئیت دریا", "address": "نوشهر", "price": 1200000},
    {"id": 3, "name": "آپارتمان مرکزی", "address": "تهران", "price": 1000000},
    {"id": 4, "name": "ویلا الماس", "address": "چالوس", "price": 3000000},
    {"id": 5, "name": "ویلا نخل", "address": "کیش", "price": 3500000},
    {"id": 6, "name": "کلبه جنگلی", "address": "ماسال", "price": 1800000},
    {"id": 7, "name": "خانه سنتی", "address": "یزد", "price": 900000},
    {"id": 8, "name": "بومگردی کویر", "address": "طبس", "price": 1100000},
    {"id": 9, "name": "هتل صدف", "address": "اصفهان", "price": 2200000},
    {"id": 10, "name": "ویلا ساحلی", "address": "انزلی", "price": 2700000},
]

def product_list_json(request):
    today = datetime.date.today()    
    weekday_num = today.weekday()    
    result = []

    for acc in ACCOMMODATIONS:
        price = acc["price"]
        
        if weekday_num in (5, 6):
            price = int(price * 0.8)
            note = "weekend -20%"
        else:
            note = "normal"

        result.append({
            "id": acc["id"],
            "name": acc["name"],
            "address": acc["address"],
            "price": price,
            "note": note
        })

    return JsonResponse(result, safe=False)
