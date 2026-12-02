from django.shortcuts import render,HttpResponse

def home(request):
    print("Hello World!!")
    return HttpResponse("Hello")

def about(request):
    return render(request,'new.html',{'name':"Jeevan"})