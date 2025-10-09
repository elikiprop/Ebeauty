from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout, get_user_model
from django.contrib.auth.decorators import login_required
from django.views.decorators.csrf import csrf_exempt
from django.urls import reverse
from django.db import IntegrityError
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from django.conf import settings
from django.http import HttpResponse, JsonResponse, HttpResponseRedirect
from django.contrib import messages
import re

from .models import Product, Cart, CartItem, Order, OrderDelivery
from .forms import OrderForm
from django_daraja.mpesa.core import MpesaClient

User = get_user_model()


# ---------------------------
# Authentication Views
# ---------------------------
def login_view(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('homepage')
        return render(request, "login.html", {"message": "Invalid username or password!"})
    return render(request, "login.html")


def logout_view(request):
    logout(request)
    return redirect("index")


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]

        if password != confirmation:
            return render(request, "register.html", {"message": "Passwords must match."})

        if User.objects.filter(email=email).exists():
            return render(request, "register.html", {"message": "Email is already registered."})

        if not validate_password_strength(password):
            return render(request, "register.html", {
                "message": "Password must be at least 8 characters long, contain at least one letter, one number, and one special character."
            })

        try:
            User.objects.create_user(username, email, password)
        except IntegrityError:
            return render(request, "register.html", {"message": "Username is already taken."})

        return redirect("login")
    return render(request, "register.html")


def validate_password_strength(password):
    return (
        len(password) >= 8 and
        re.search(r"[A-Za-z]", password) and
        re.search(r"\d", password) and
        re.search(r"[!@#$%^&*(),.?\":{}|<>]", password)
    )


# ---------------------------
# Home & Product Views
# ---------------------------
def homepage(request):
    products = Product.objects.all()
    return render(request, 'homepage.html', {'products': products})


def product_detail(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    return render(request, 'product_detail.html', {'product': product})


# ---------------------------
# Cart Management
# ---------------------------
@receiver(post_save, sender=User)
def create_cart_for_user(sender, instance, created, **kwargs):
    if created:
        Cart.objects.create(user=instance)


@login_required
def add_to_cart(request, product_id):
    product = get_object_or_404(Product, id=product_id)
    cart, _ = Cart.objects.get_or_create(user=request.user)
    cart_item, created = CartItem.objects.get_or_create(cart=cart, product=product)
    if not created:
        cart_item.quantity += 1
        cart_item.save()
    messages.success(request, f"{cart_item.quantity} x '{product.name}' added to your cart successfully!")
    return redirect('homepage')


@login_required
def cart(request):
    cart, _ = Cart.objects.get_or_create(user=request.user)
    cart_items = cart.cart_items.all()
    total_price = cart.total_price()
    return render(request, 'cart.html', {'cart_items': cart_items, 'total_price': total_price})


@login_required
def remove_from_cart(request, cart_item_id):
    cart_item = get_object_or_404(CartItem, id=cart_item_id, cart__user=request.user)
    cart_item.delete()
    return redirect('cart')


@login_required
def checkout(request):
    cart = Cart.objects.filter(user=request.user).first()
    if not cart or not cart.cart_items.exists():
        return redirect('cart')
    total_price = cart.total_price()
    return render(request, 'checkout.html', {'cart': cart, 'total_price': total_price})


# ---------------------------
# Mpesa Payment
# ---------------------------


# Seller's shop coordinates (example: Mombasa)
SELLER_LAT = -4.0435
SELLER_LNG = 39.6682


def haversine(lat1, lon1, lat2, lon2):
    """Calculate the distance (km) between two GPS points."""
    R = 6371  # Earth radius in km
    dLat = radians(lat2 - lat1)
    dLon = radians(lon2 - lon1)
    a = sin(dLat/2)**2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dLon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1 - a))
    return R * c


@csrf_exempt
@login_required
def mpesa_payment(request):
    context = {}
    cart = Cart.objects.filter(user=request.user).first()

    if not request.user.is_authenticated:
        return redirect('login')
    if not cart or not cart.cart_items.exists():
        return redirect('cart')

    if request.method == 'POST':
        form = OrderForm(request.POST)
        if form.is_valid():
            delivery = form.save(commit=False)
            delivery.user = request.user
            delivery.save()

            # Calculate total price including delivery
            total_with_delivery = cart.total_price() + delivery.delivery_fee


            # Create order
            order = Order.objects.create(
                user=request.user,
                total_price=total_with_delivery,
                status='pending'
            )

            for item in cart.cart_items.all():
                order.cart_items.add(item)

            # Clear cart
            cart.cart_items.all().delete()

            # Build email summary
            item_details = "\n".join([
                f" - {ci.product.name} (x{ci.quantity}) - Ksh {ci.product.price * ci.quantity:.2f}"
                for ci in order.cart_items.all()
            ])

            receipt_message = (
                f"Dear {delivery.full_name},\n\n"
                f"Thank you for your order (Order ID: {order.id}).\n"
                f"Delivery Location: {delivery.delivery_location}\n"
                f"Items Ordered:\n{item_details}\n\n"
                f"Delivery Fee: Ksh {delivery.delivery_fee}\n"
                f"Total Price (incl. delivery): Ksh {total_with_delivery:.2f}\n\n"
                f"We'll notify you once your order is out for delivery.\n"
                f"Thank you for shopping with TRIM Fashion!"
            )

            try:
                send_mail(
                    subject="Order Confirmation - TRIM Fashion",
                    message=receipt_message,
                    from_email=settings.EMAIL_HOST_USER,
                    recipient_list=[request.user.email],
                    fail_silently=False,
                )

                # Simulate M-Pesa STK push (replace with real client)
                # cl = MpesaClient()
                # cl.stk_push(
                #     delivery.phone_number,
                #     int(total_with_delivery),
                #     "OrderPayment",
                #     f"Payment for Order #{order.id}",
                #     'https://api.darajambili.com/express-payment'
                # )

                context['result'] = f"Payment initiated successfully! Delivery Fee: Ksh {delivery.delivery_fee}"
            except Exception as e:
                context['result'] = f"Error sending email: {e}"
        else:
            context['result'] = "Invalid delivery details. Please try again."
    else:
        form = OrderForm()

    context.update({'form': form, 'cart': cart})
    return render(request, 'mpesa_payment.html', context)



def stk_push_callback(request):
    return HttpResponse("STK push callback received")


@login_required
def payment_success(request, order_id):
    order = get_object_or_404(Order, id=order_id, user=request.user)
    return render(request, 'payment_success.html', {'order': order})


# ---------------------------
# Static Pages
# ---------------------------
def about(request):
    return render(request, 'about.html')


def index(request):
    return render(request, 'index.html')


def contact_us(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        subject = request.POST.get('subject')
        message = request.POST.get('message')

        if not all([name, email, subject, message]):
            return JsonResponse({'success': False, 'message': 'All fields are required.'})

        full_message = f"Message from {name} ({email}):\nSubject: {subject}\nMessage:\n{message}"

        try:
            send_mail(
                f"New Contact Us Message: {subject}",
                full_message,
                settings.EMAIL_HOST_USER,
                [settings.EMAIL_HOST_USER],
                fail_silently=False,
            )
            return JsonResponse({'success': True, 'message': 'Your message has been sent successfully!'})
        except Exception as e:
            return JsonResponse({'success': False, 'message': f"An error occurred: {e}"})

    return render(request, 'contact.html')

