from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse


def home(request):
    return HttpResponse("Django MVP is running")

def instagram_done(request):
    return HttpResponse("Instagram login success (MVP)")