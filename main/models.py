from django.db import models

class Game(models.Model):
    title = models.CharField('Название', max_length=200)
    genre = models.CharField('Жанр', max_length=100)
    price = models.DecimalField('Цена', max_digits=10, decimal_places=2)
    image = models.ImageField('Обложка', upload_to='games_photo/', blank=True, null=True)
    description = models.TextField('Описание', blank=True)
    created_at = models.DateTimeField('Добавлено', auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Игра'
        verbose_name_plural = 'Игры'
        ordering = ['-created_at']
