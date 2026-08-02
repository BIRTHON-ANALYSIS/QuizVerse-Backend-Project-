from django.http import JsonResponse


def home(request):
    return JsonResponse({
        "message": "Welcome to QuizVerse API",
        "version": "1.0.0",
        "status": "running"
    })