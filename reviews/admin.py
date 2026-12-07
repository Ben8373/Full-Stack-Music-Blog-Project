from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Genre, Review, Comment


@admin.register(Genre)
class GenreAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}


@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ('album_title', 'artist_name', 'genre', 'rating', 'author', 'created_on')
    list_filter = ('genre', 'rating', 'created_on')
    search_fields = ('album_title', 'artist_name', 'content')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('author', 'review', 'created_on')
    list_filter = ('created_on',)
    search_fields = ('body', 'author__username')
