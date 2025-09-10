from django.http.response import JsonResponse

def reservation(request):
    booking_list1 = {
        'name' : 'Kaj',
        'date' : '2025-10-9',
        'condition' : '0'
    }
    booking_list2 = {
        'name' : 'Almas',
        'date' : '2025-9-9',
        'condition' : '-1'
    }
    booking_list3 = {
        'name' : 'Nakhl',
        'date' : '2025-11-9',
        'condition' : '1'
    }
    reservation_list = [booking_list1, booking_list2, booking_list3]
    return JsonResponse(reservation_list, safe=False)
