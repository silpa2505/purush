from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
def shop(request):
    return HttpResponse('<h1>is the my lovely</h1>')
