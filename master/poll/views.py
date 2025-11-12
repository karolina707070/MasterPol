from django.shortcuts import render

# Create your views here.
def spisok(request):
    return render(request, 'spisok.html')