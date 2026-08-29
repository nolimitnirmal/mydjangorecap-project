from django.shortcuts import HttpResponse, render

# Create your views here.


def home(request):
    return HttpResponse("Hello, World! This is the home page.")
