from django.contrib import admin
from .models import Recipe, Rating


@admin.register(Recipe)
class RecipeAdmin(admin.ModelAdmin):
    list_display = ('title', 'seller', 'average_rating', 'created_at')
    list_filter = ('created_at', 'seller')
    search_fields = ('title', 'description')
    readonly_fields = ('average_rating', 'created_at', 'updated_at')


@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('recipe', 'customer', 'rating', 'created_at')
    list_filter = ('rating', 'created_at')
    search_fields = ('recipe__title', 'customer__username')

