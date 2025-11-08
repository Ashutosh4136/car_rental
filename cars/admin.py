from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import CarCategory, Car, CarImage

class CarImageInline(admin.TabularInline):
    model = CarImage
    extra = 3

class CarAdmin(admin.ModelAdmin):
    list_display = ('name', 'brand', 'category', 'price_per_day', 'availability')
    list_filter = ('category', 'availability', 'fuel_type', 'transmission')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [CarImageInline]

class CarCategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug': ('name',)}

admin.site.register(CarCategory, CarCategoryAdmin)
admin.site.register(Car, CarAdmin)
