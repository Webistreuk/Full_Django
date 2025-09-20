from django.db import models

class Author(models.Model):
    name = models.CharField(max_length=100, verbose_name="Имя автора")
    country = models.CharField(max_length=100, verbose_name="Страна автора")
    
    def __str__(self):
        return self.name

class Book(models.Model):
    author = models.ForeignKey(Author, on_delete=models.CASCADE, verbose_name="Автор")
    title = models.CharField(max_length=200, verbose_name="Название книги")
    published_year = models.IntegerField(verbose_name="Год публикации")
    is_available = models.BooleanField(default=True, verbose_name="Доступна для выдачи")
    
    def __str__(self):
        return self.title