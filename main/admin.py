from django.contrib import admin
from .models import Game

@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ('title', 'genre', 'price', 'created_at')
    list_filter = ('genre', 'created_at')
    search_fields = ('title', 'genre')