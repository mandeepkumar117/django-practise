from django.shortcuts import render, redirect
from .models import *
from .serializers import *  # (optional, can remove if not used)
from django.contrib.auth.hashers import make_password, check_password
from django.contrib import messages


# # ---------------- HOME ----------------
def home(request):
    if 'user_email' not in request.session:
        messages.error(request, "You must login first!")
        return redirect('login')

    products = Product.objects.all()
    return render(request, 'home.html', {'products': products})


# # ---------------- REGISTER ----------------
def register_page(request):
    if request.method == "POST":
        email = request.POST['email']
        username = request.POST['username']
        password = request.POST['password']
        cpassword = request.POST['cpassword']

        if password == cpassword:
            Registration.objects.create(
                email=email,
                username=username,
                password=make_password(password)
            )
            messages.success(request, "Registration successful ✅")
            return redirect('login')
        else:
            messages.error(request, "Passwords do not match")

    return render(request, 'registration.html')


# # ---------------- LOGIN ----------------
def login_page(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']

        try:
            user = Registration.objects.get(email=email)
        except Registration.DoesNotExist:
            messages.error(request, "User not found")
            return redirect('login')

        if not check_password(password, user.password):
            messages.error(request, "Invalid password")
            return redirect('login')

        # session create
        request.session['user_email'] = user.email
        messages.success(request, "Login successful ✅")

        return redirect('home')

    return render(request, 'login.html')


# # ---------------- LOGOUT ----------------
def logout_view(request):
    request.session.flush()
    messages.success(request, "Logged out successfully ✅")
    return redirect('login')


# # # ---------------- ADD PRODUCT ----------------
def add_product(request):
    if 'user_email' not in request.session:
        messages.error(request, "You must login first!")
        return redirect('login')

    if request.method == "POST":
        name = request.POST.get('name')
        description = request.POST.get('description')
        price = request.POST.get('price')
        image = request.FILES.get('image')

        if not name or not description or not price:
            messages.error(request, "All fields are required!")
            return redirect('add_product')

        Product.objects.create(
            name=name,
            description=description,
            price=price,
            image=image
        )

        messages.success(request, "Product added successfully ✅")
        return redirect('add_product')

    return render(request, 'add_product.html')




# # ---------------- ADD TO CART ----------------
def add_to_cart(request, product_id):
    if 'user_email' not in request.session:
        messages.error(request, "You must login first!")
        return redirect('login')

    try:
        product = Product.objects.get(id=product_id)
    except Product.DoesNotExist:
        messages.error(request, "Product not found")
        return redirect('home')

    cart = request.session.get('cart', {})
    cart[str(product.id)] = cart.get(str(product.id), 0) + 1
    request.session['cart'] = cart

    messages.success(request, f"{product.name} added to cart ✅")
    return redirect('home')




# # ---------------- CART PAGE ----------------
def cart_page(request):
    if 'user_email' not in request.session:
        messages.error(request, "Please login first!")
        return redirect('login')

    cart = request.session.get('cart', {})

    cart_items = []
    total = 0

    for product_id, quantity in cart.items():
        try:
            product = Product.objects.get(id=product_id)
            subtotal = product.price * quantity
            total += subtotal

            cart_items.append({
                'product': product,
                'quantity': quantity,
                'subtotal': subtotal
            })
        except Product.DoesNotExist:
            continue

    return render(request, 'cart.html', {
        'cart_items': cart_items,
        'total': total
    })
        

# # ---------------- REMOVE FROM CART ----------------
def remove_from_cart(request, product_id):
    if 'user_email' not in request.session:
        messages.error(request, "Please login first!")
        return redirect('login')

    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        del cart[str(product_id)]
        request.session['cart'] = cart
        messages.success(request, "Product removed ✅")
    else:
        messages.error(request, "Product not in cart")

    return redirect('cart_page')         


# # ---------------- INCREASE QUANTITY ----------------
def increase_quantity(request, product_id):
    if 'user_email' not in request.session:
        messages.error(request, "Please login first!")
        return redirect('login')

    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        cart[str(product_id)] += 1

    request.session['cart'] = cart
    return redirect('cart_page')


# # ---------------- DECREASE QUANTITY ----------------
def decrease_quantity(request, product_id):
    if 'user_email' not in request.session:
        messages.error(request, "Please login first!")
        return redirect('login')

    cart = request.session.get('cart', {})

    if str(product_id) in cart:
        if cart[str(product_id)] > 1:
            cart[str(product_id)] -= 1
        else:
            del cart[str(product_id)]

    request.session['cart'] = cart
    return redirect('cart_page')       

