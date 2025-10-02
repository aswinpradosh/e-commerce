from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .forms import RegisterForm
from django.contrib.auth.decorators import login_required
from .models import Product  # Your product model

def home_view(request):
    return render(request, "home.html")

def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration successful! Please log in.')
            return redirect('login')
        else:
            messages.error(request, 'Registration failed. Check the errors.')
    else:
        form = RegisterForm()
    return render(request, 'accounts/register.html', {'form': form})

def login_view(request):
    # Show login warning if redirected due to protected page
    if 'next' in request.GET:
        messages.warning(request, "Please log in to access this page")
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "Logged in successfully.")
            return redirect("dashboard")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, "accounts/login.html", {"form": form})

def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully.')
    return redirect('login')

@login_required(login_url='/accounts/login/')
def dashboard_view(request):
    return render(request, 'accounts/dashboard.html')

@login_required(login_url='/accounts/login/')
def order_history_view(request):
    return render(request, 'accounts/order_history.html')

@login_required(login_url='/accounts/login/')
def cart_view(request):
    return render(request, 'accounts/cart.html')

@login_required(login_url='/accounts/login/')
def products_view(request):
    products = Product.objects.all()
    return render(request, 'products.html', {'products': products})

@login_required(login_url='/accounts/login/')
def delete_product(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    product.delete()
    messages.success(request, f'Product "{product.name}" deleted successfully.')
    return redirect('products')
@login_required(login_url='/accounts/login/')
def cart(request, product_id):
    product = get_object_or_404(Product, pk=product_id)
    cart = request.session.get('cart', {})  # get current cart or empty dict
    product_id_str = str(product_id)
    cart[product_id_str] = cart.get(product_id_str, 0) + 1  # add or increment
    request.session['cart'] = cart  # save updated cart to session
    messages.success(request, f'Added {product.name} to your cart.')
    return redirect('cart')  
@login_required(login_url='/accounts/login/')
def add_to_cart_view(request):
    cart = request.session.get('cart', {})
    if not cart:
        # Empty cart case
        return render(request, 'accounts/cart.html', {'cart_items': [], 'total_price': 0})

    product_ids = cart.keys()
    products = Product.objects.filter(id__in=product_ids)

    cart_items = []
    total_price = 0
    for product in products:
        quantity = cart[str(product.id)]
        item_total = product.price * quantity
        total_price += item_total
        cart_items.append({
            'product': product,
            'quantity': quantity,
            'item_total': item_total,
        })

    context = {
        'cart_items': cart_items,
        'total_price': total_price,
    }
    return render(request, 'accounts/cart.html', context)

@login_required(login_url='/accounts/login/')
def remove_from_cart(request, product_id):
    cart = request.session.get('cart', {})
    product_id_str = str(product_id)
    if product_id_str in cart:
        del cart[product_id_str]
        request.session['cart'] = cart  # save updated cart
        messages.success(request, 'Product removed from cart.')
    return redirect('cart')