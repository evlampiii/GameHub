from django.shortcuts import render, get_object_or_404,  redirect
from .models import Game
from .cart import Cart

def home(request):
    games_photo = Game.objects.all()[:8]
    return render(request, 'main/home.html', {'games_photo': games_photo})

def base(request):
    return render(request, 'main/base.html')

def game_detail(request, game_id):
    game = get_object_or_404(Game, id=game_id)[:8]
    return render(request, 'main/game_detail.html', {'game': game})


def cart_add(request, game_id):
    cart = Cart(request)
    cart.add(game_id=game_id)
    return redirect('cart_detail')

def cart_remove(request, game_id):
    cart = Cart(request)
    cart.remove(game_id)
    return redirect('cart_detail')

def cart_detail(request):
    cart = Cart(request)
    return render(request, 'main/cart_detail.html', {'cart': cart})

def games_list(request):
    games = Game.objects.all()
    return render(request, 'main/games_list.html', {'games': games})