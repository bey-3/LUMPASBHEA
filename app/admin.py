from django.contrib import admin
from .models import Artisan, Category, Product,Review,UserProfile

admin.site.register(Artisan)
admin.site.register(Category)
admin.site.register(Product)
admin.site.register(Review)
admin.site.register(UserProfile)

