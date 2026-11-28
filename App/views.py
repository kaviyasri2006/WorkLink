from django.shortcuts import render

# Create your views here.
def hiResponse(request):
    return render(request,"./homepage.html")

def signUpResponse(request):
    return render(request,"./signup.html")