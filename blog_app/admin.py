from django.contrib import admin
from .models import Post, Category

# Register your models here.



@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # Какие колонки отображать в общем списке статей
    list_display = ('id', 'title', 'published', 'created_at')

    # По каким полям можно фильтровать список сбоку
    list_filter = ('published', 'created_at')

    # По каким полям будет работать строка текстового поиска
    search_fields = ('title', 'content')

    # Магия: при вводе title, поле slug будет заполняться автоматически транслитом!
    prepopulated_fields = {'slug': ('title',)}


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'title')
    prepopulated_fields = {'slug': ('title',)}
