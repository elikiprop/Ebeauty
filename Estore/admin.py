from django.contrib import admin
from .models import User, Product, Cart, CartItem, Order, OrderDelivery

# -----------------------
# Product Admin
# -----------------------
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'price', 'stock')
    search_fields = ('name',)
    list_filter = ('category', 'price')
    ordering = ('name',)


# -----------------------
# Cart Admin
# -----------------------
@admin.register(Cart)
class CartAdmin(admin.ModelAdmin):
    list_display = ('user', 'created_at', 'total_price')
    search_fields = ('user__username',)
    list_filter = ('created_at',)


# -----------------------
# Cart Item Admin
# -----------------------
@admin.register(CartItem)
class CartItemAdmin(admin.ModelAdmin):
    list_display = ('product', 'cart', 'quantity', 'item_total_price')
    search_fields = ('product__name',)
    list_filter = ('cart',)


# -----------------------
# Order Admin
# -----------------------
@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'total_price', 'status', 'created_at')
    search_fields = ('user__username', 'id')
    list_filter = ('status', 'created_at')
    ordering = ('-created_at',)


# -----------------------
# Order Delivery Admin
# -----------------------
@admin.register(OrderDelivery)
class OrderDeliveryAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'full_name', 'delivery_location', 'phone_number', 'created_at')
    search_fields = ('full_name', 'user__username')
    list_filter = ('user', 'created_at')


# -----------------------
# User Admin
# -----------------------
@admin.register(User)
class CustomUserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'is_staff', 'is_active', 'date_joined')
    search_fields = ('username', 'email')
    list_filter = ('is_staff', 'is_active', 'date_joined')


# -----------------------
# Admin Header Branding
# -----------------------
admin.site.site_header = "TRIM Fashion Admin Panel"
admin.site.site_title = "TRIM Fashion Admin"
admin.site.index_title = "Welcome to TRIM Fashion Store Administration"
