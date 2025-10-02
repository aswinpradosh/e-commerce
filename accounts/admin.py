from django.contrib import admin
from .models import Product

class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'image_thumbnail')
    
    def image_thumbnail(self, obj):
        if obj.image:
            return f'<img src="{obj.image.url}" width="50" height="50" />'
        return '-'
    image_thumbnail.allow_tags = True
    image_thumbnail.short_description = 'Image'
    
admin.site.register(Product, ProductAdmin)
