

# Register your models here.

from django.contrib import admin
from .models import Category, Product, Review 

class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)

class ProductAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'category', 'price')
    list_filter = ('category',)
    search_fields = ('name', 'description')

class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'product', 'author', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('author', 'text')

admin.site.register(Category, CategoryAdmin)
admin.site.register(Product, ProductAdmin)
admin.site.register(Review, ReviewAdmin)