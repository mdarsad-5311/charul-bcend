from django.contrib import admin
from .models import Service, Project, ProcessStep, Testimonial, CompanyStat, ContactInquiry


@admin.register(Service)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('number', 'title', 'display_order', 'is_active', 'updated_at')
    list_editable = ('display_order', 'is_active')
    search_fields = ('number', 'title', 'description')
    list_filter = ('is_active',)
    ordering = ('display_order', 'id')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'location',
        'year',
        'is_featured',
        'display_order',
        'is_active',
    )
    list_editable = ('display_order', 'is_active', 'is_featured')
    search_fields = ('title', 'category', 'location', 'scope', 'client')
    list_filter = ('category', 'is_active', 'is_featured', 'year')
    prepopulated_fields = {'slug': ('title',)}
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('display_order', 'id')
    fieldsets = (
        ('Basic Information', {
            'fields': ('title', 'slug', 'category', 'is_active', 'is_featured', 'display_order')
        }),
        ('Details', {
            'fields': ('location', 'year', 'scope', 'client', 'short_description', 'description')
        }),
        ('Media', {
            'fields': ('image',)
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )


@admin.register(ProcessStep)
class ProcessStepAdmin(admin.ModelAdmin):
    list_display = ('number', 'title', 'display_order', 'is_active', 'updated_at')
    list_editable = ('display_order', 'is_active')
    search_fields = ('number', 'title', 'description')
    list_filter = ('is_active',)
    ordering = ('display_order', 'id')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ('quote_preview', 'client_name', 'company', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    search_fields = ('quote', 'client_name', 'company')
    list_filter = ('is_active',)
    ordering = ('display_order', 'id')
    readonly_fields = ('created_at', 'updated_at')

    def quote_preview(self, obj):
        return obj.quote[:60] + '...' if len(obj.quote) > 60 else obj.quote
    quote_preview.short_description = 'Quote'


@admin.register(CompanyStat)
class CompanyStatAdmin(admin.ModelAdmin):
    list_display = ('value', 'label', 'display_order', 'is_active')
    list_editable = ('display_order', 'is_active')
    search_fields = ('value', 'label')
    list_filter = ('is_active',)
    ordering = ('display_order', 'id')
    readonly_fields = ('created_at', 'updated_at')


@admin.register(ContactInquiry)
class ContactInquiryAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'phone', 'company', 'status', 'created_at')
    list_editable = ('status',)
    search_fields = ('name', 'email', 'phone', 'company', 'message')
    list_filter = ('status', 'created_at')
    readonly_fields = ('name', 'email', 'phone', 'company', 'message', 'created_at', 'updated_at')
    ordering = ('-created_at',)

    def has_add_permission(self, request):
        # Contact inquiries are submitted from the public frontend API
        return False
