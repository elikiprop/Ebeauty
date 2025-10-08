from django.db import models
from django.contrib.auth.models import AbstractUser

# -----------------------
# Custom User Model
# -----------------------
class User(AbstractUser):
    """Custom user model (extendable if needed later)."""
    pass

    def __str__(self):
        return self.username


# -----------------------
# Product Model
# -----------------------
class Product(models.Model):
    CATEGORY_CHOICES = [
        ('clothes', 'Clothes'),
        ('oils', 'Oils'),
        ('others', 'Others'),
    ]

    name = models.CharField(max_length=120)
    description = models.TextField()
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, default='clothes')
    price = models.DecimalField(max_digits=10, decimal_places=2)
    stock = models.PositiveIntegerField()
    image = models.ImageField(upload_to='Estore/files/products_images', null=True, blank=True)


    def __str__(self):
        return f"{self.name} ({self.category})"


# -----------------------
# Cart Model
# -----------------------
class Cart(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    def total_price(self):
        return sum(item.item_total_price() for item in self.cart_items.all())

    def __str__(self):
        return f"Cart for {self.user.username}"


# -----------------------
# Cart Item Model
# -----------------------
class CartItem(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    cart = models.ForeignKey(Cart, on_delete=models.CASCADE, related_name='cart_items')
    quantity = models.PositiveIntegerField(default=1)

    def item_total_price(self):
        return self.product.price * self.quantity

    def __str__(self):
        return f"{self.quantity} × {self.product.name}"


# -----------------------
# Order Model
# -----------------------
class Order(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('paid', 'Paid'),
        ('cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)
    cart_items = models.ManyToManyField(CartItem, blank=True, related_name='orders')

    def __str__(self):
        return f"Order #{self.id} by {self.user.username} ({self.status})"


# -----------------------
# Order Delivery Model
# -----------------------
class OrderDelivery(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    delivery_location = models.CharField(max_length=255)
    phone_number = models.CharField(max_length=20)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    delivery_fee = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.full_name} - {self.delivery_location}"

