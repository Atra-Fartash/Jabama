from django.http.response import JsonResponse
import json

def payment(request):
    with open("transactions.json", "r") as fp:
        return JsonResponse(json.load(fp), safe=False)
