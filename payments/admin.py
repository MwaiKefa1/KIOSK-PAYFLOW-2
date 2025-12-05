from django.contrib import admin
from .models import WaterPayment


@admin.register(WaterPayment)
class WaterPaymentAdmin(admin.ModelAdmin):
    list_display = ['phone', 'liters', 'amount', 'mpesa_ref', 'status', 'created']
    list_filter = ['status', 'created']
    search_fields = ['phone', 'mpesa_ref']
    readonly_fields = ['created', 'updated']
    ordering = ['-created']
