from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import CompanyInfo

@admin.register(CompanyInfo)
class CompanyInfoAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'address')
    list_filter = ('name',)
    search_fields = ('name', 'email', 'phone')
    ordering = ('name',)
