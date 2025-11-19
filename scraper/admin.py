from django.contrib import admin
from .models import CompanySite, Job


@admin.register(CompanySite)
class CompanySiteAdmin(admin.ModelAdmin):
    list_display = ['company_name', 'url', 'is_active', 'last_scraped', 'scrape_frequency_hours']
    list_filter = ['is_active', 'created_at']
    search_fields = ['company_name', 'url']
    readonly_fields = ['created_at', 'updated_at', 'last_scraped']


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ['title', 'company', 'location', 'is_active', 'scraped_at']
    list_filter = ['is_active', 'company_site', 'scraped_at']
    search_fields = ['title', 'company', 'description', 'location']
    readonly_fields = ['scraped_at', 'updated_at']
    date_hierarchy = 'scraped_at'
