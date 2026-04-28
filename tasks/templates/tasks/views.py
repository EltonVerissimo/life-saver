from django.shortcuts import render

def index(request):
    return render(request, "tasks/pages/home.html")