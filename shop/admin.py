from django.contrib import admin
from django.utils.html import format_html
from .models import Branch, Category, Product, ProductImage, BlogPost, ContactMessage


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ('name', 'address', 'whatsapp_number', 'is_active', 'created_at')
    list_filter = ('is_active',)
    search_fields = ('name', 'address')
    list_editable = ('is_active',)
    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'address', 'description', 'is_active')
        }),
        ('Contact', {
            'fields': ('whatsapp_number', 'email', 'phone')
        }),
        ('Location', {
            'fields': ('map_link',)
        }),
    )


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name',)


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 1
    fields = ('image', 'image_preview', 'is_primary', 'order')
    readonly_fields = ('image_preview',)

    def image_preview(self, obj):
        if obj.image:
            return format_html('<img src="{}" style="height: 60px; border-radius: 4px;" />', obj.image.url)
        return "-"
    image_preview.short_description = 'Preview'


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'branch', 'category', 'weight', 'metal_type', 'is_featured', 'is_available', 'created_at')
    list_filter = ('branch', 'category', 'is_featured', 'is_available')
    search_fields = ('name', 'description')
    list_editable = ('is_featured', 'is_available')
    prepopulated_fields = {'slug': ('name',)}
    inlines = [ProductImageInline]
    fieldsets = (
        ('Basic Info', {
            'fields': ('name', 'slug', 'description')
        }),
        ('Classification', {
            'fields': ('branch', 'category')
        }),
        ('Pricing & Status', {
            'fields': ('price', 'is_featured', 'is_available')
        }),
    )


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'is_published', 'published_at')
    list_filter = ('is_published',)
    search_fields = ('title', 'content')
    list_editable = ('is_published',)
    prepopulated_fields = {'slug': ('title',)}
    fieldsets = (
        ('Content', {
            'fields': ('title', 'slug', 'content', 'cover_image')
        }),
        ('Status', {
            'fields': ('is_published',)
        }),
    )


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'branch', 'is_read', 'sent_at')
    list_filter = ('is_read', 'branch')
    search_fields = ('name', 'email', 'message')
    list_editable = ('is_read',)
    readonly_fields = ('name', 'email', 'subject', 'message', 'branch', 'sent_at')

    def has_add_permission(self, request):
        return False