from django.shortcuts import render
from main.models import Game

def games_list(request):
    games = Game.objects.all()
    return render(request, 'games/games_list.html', {'games': games})