



# Register your models here.

# admin.py
from django.contrib import admin
from django.contrib.admin import ModelAdmin
from .models import Article

# Terminal


# admin.py
class ArticleAdmin(admin.ModelAdmin):
    list_display = ('id','titre','date_creation')
    search_fields = ('titre',)

admin.site.register(Article,ArticleAdmin)