from urllib import request

from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request, 'index.html')
def service_details(request):
    return render(request, 'service-details.html')
def starter(request):
    return render(request, 'starter-page.html')
def terms(request):
    return render(request, 'terms.html')
def privacy(request):
    return render(request, 'privacy.html')
def portfolio(request):
    return render(request, 'portfolio-details.html')
def int404(request):
    return render(request, '404.html')
