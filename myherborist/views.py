from django.http import JsonResponse


def health(request):
    return JsonResponse({"status": "ok", "message": "API is running"})
