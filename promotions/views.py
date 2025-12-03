from django.shortcuts import render

def promotions_view(request):
    return render(request, 'promotions/promotions.html')