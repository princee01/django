from django.http import HttpResponse
from django.shortcuts import render
# we are creating routs

def home(request):
    # return HttpResponse("hello world, you are at chai aur django home page")
    return render(request,'website/index.html')

def about(request):
    #return HttpResponse("hello world, you are at chai aur django about page")
    return render(request,'website/index.html')

def contact(request):
    return HttpResponse("hello world, you are at chai aur django contact page")
