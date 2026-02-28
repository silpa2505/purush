from django.shortcuts import render

# Create your views here
from django.http import HttpResponse
def lehanga(request):
    return HttpResponse('<h1>this is my favourite</h1>')
