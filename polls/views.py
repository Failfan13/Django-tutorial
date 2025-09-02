from django.http import HttpResponse
# from polls.models import Question, Choice


def index(request):
    return HttpResponse("Hello, world. You're at the polls index.")