from django.db import models

class Article(models.Model):
    title = models.CharField(max_length=26)
    context = models.TextField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

class Meta:
    ordering = ('name')
    verbose_name = 'Категорию'