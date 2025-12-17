from django.contrib import admin
from .models import Order, OrderItem

class OrderItemInline(admin.TabularInline):
    model = OrderItem
    extra = 0

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'created', 'first_name', 'last_name', 'status', 'total_cost')
    list_filter = ('status', 'created', 'delivery_date')
    search_fields = ('first_name', 'last_name', 'email', 'phone', 'address')
    inlines = [OrderItemInline]
    readonly_fields = ('created', 'updated')
    
    fieldsets = (
        (None, {
            'fields': ('user', 'status', 'total_cost')
        }),
        ('Customer Information', {
            'fields': ('first_name', 'last_name', 'phone', 'email', 'address', 'comment')
        }),
        ('Delivery', {
            'fields': ('delivery_date', 'delivery_time')
        }),
        ('Timestamps', {
            'fields': ('created', 'updated'),
            'classes': ('collapse',)
        }),
    )