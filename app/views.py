from django.shortcuts import render

# Create your views here.
def yogi(request):
    return render(request,'yogi.html')

def luv(request):
    return render(request,'luv.html')
