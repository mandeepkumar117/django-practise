from django.urls import path, include
from . import views
# from .routers import urlpatterns as router_urls
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    # 🔹 Template pages
    path('', views.home, name='home'), 
    path('home/', views.home),
    path('register-page/', views.register_page),
    path('login/', views.login_page, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('add-product/', views.add_product, name='add_product'), 
    path('add-to-cart/<int:product_id>/', views.add_to_cart, name='add_to_cart'),   
    path('cart/', views.cart_page, name='cart_page'),
    path('cart/remove/<int:product_id>/', views.remove_from_cart, name='remove_from_cart'),
    # urls.py
path('cart/increase/<int:product_id>/', views.increase_quantity, name='increase_quantity'),
path('cart/decrease/<int:product_id>/', views.decrease_quantity, name='decrease_quantity'),

    # 🔹 API routes
    # path('api/', include(router_urls)),

    # 🔹 JWT (optional)
    path('api/token/', TokenObtainPairView.as_view()),
    path('api/token/refresh/', TokenRefreshView.as_view()),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)