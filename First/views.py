from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    # return HttpResponse("Hola , amigo")
    return render(request ,'website/index.html')

def about (request):
    # return HttpResponse("Hola , about")
    return render(request,'website/condition.html')


def contact(request):
    # return HttpResponse("Hola , contact")
    return render(request,'website/contact.html')