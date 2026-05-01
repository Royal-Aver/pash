from django.contrib import admin

from orders.models import Order, OrderItem


class OrderTabulareAdmin(admin.TabularInline):
    model = Order
    fields = (
        "status",
        "payment_on_get",
        "requires_delivery",
        "is_paid",)
    extra = 0


class OrderItemTabularAdmin(admin.TabularInline):
    model = OrderItem
    fields = ("product", "name", "price", "quantity")
    extra = 0


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "user",
        "status",
        "payment_on_get",
        "created_timestamp")
    search_fields = ("id",)
    list_filter = (
        "requires_delivery",
        "status",)
    inlines = [OrderItemTabularAdmin,]


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = (
        "order",
        "product",
        "name",
        "price",
        "quantity",
        "products_price")
    search_fields = ("order__id",)



# admin.site.register(Order)
# admin.site.register(OrderItem)