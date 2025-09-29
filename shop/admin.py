from django.contrib import admin
# Register Product and ProductImage with inline
from .models import Product, ProductImage

class ProductImageInline(admin.TabularInline):
	model = ProductImage
	extra = 1

class ProductAdmin(admin.ModelAdmin):
	inlines = [ProductImageInline]

admin.site.register(Product, ProductAdmin)
# Register your models here.
