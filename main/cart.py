class Cart:
    def __init__(self, request):
        self.session = request.session
        cart = self.session.get('cart')
        if not cart:
            cart = self.session['cart'] = {}
        self.cart = cart

    def add(self, game_id, quantity=1):
        game_id = str(game_id)
        if game_id not in self.cart:
            self.cart[game_id] = {'quantity': quantity}
        else:
            self.cart[game_id]['quantity'] += quantity
        self.save()

    def remove(self, game_id):
        game_id = str(game_id)
        if game_id in self.cart:
            del self.cart[game_id]
            self.save()

    def save(self):
        self.session.modified = True

    def __iter__(self):
        from .models import Game
        game_ids = self.cart.keys()
        games = Game.objects.filter(id__in=game_ids)
        for game in games:
            self.cart[str(game.id)]['game'] = game

        for item in self.cart.values():
            yield item

    def __len__(self):
        return sum(item['quantity'] for item in self.cart.values())

    def get_total_price(self):
        return sum(item['game'].price * item['quantity'] for item in self)

    def clear(self):
        self.session['cart'] = {}
        self.save()