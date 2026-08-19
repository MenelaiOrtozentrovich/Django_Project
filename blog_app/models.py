from django.db import models

# Create your models here.

class Category(models.Model):
    # Название категории (например: "Технологии", "Дизайн")
    title = models.CharField(max_length=100)

    # Идентификатор для URL (например: "tehnologii")
    # unique=True гарантирует, что в базе не будет двух категорий с одинаковым slug.
    slug = models.SlugField(unique=True)


class Post(models.Model):
    title = models.CharField(max_length=255)
    slug = models.SlugField(unique=True)
    content = models.TextField()
    author = models.CharField(max_length=255)

    # Флаг "Черновик" или "Опубликовано". По умолчанию - черновик.
    published = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    views_count = models.PositiveIntegerField(default=0)

    def increase_views_count(self):
        self.views_count += 1
        self.save()
        # Увеличьте self.views_count на 1
        # Обязательно вызовите self.save(), чтобы зафиксировать изменение в БД

    def __str__(self):
        return self.title

    category = models.ForeignKey('Category', on_delete=models.CASCADE, related_name='posts')
