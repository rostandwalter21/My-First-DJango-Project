from django.contrib import admin
from django.urls import path, include, re_path
from django.shortcuts import redirect

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('Home.urls')),
    path('', include('Authentications.urls')),
    path('', include('Accounts.urls')),
    path('', include('Administration.urls')),
    path('', include('Categories.urls')),
    path('', include('Product.urls')),
    path('', include('Borrow.urls')),
    path('', include('Payment.urls')),
    path('', include('Cart.urls')),
    path('', include('Review.urls')),
    path('', include('Subscription.urls')),
    path('', include('Testimonial.urls')),
    path('', include('Contact.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL,
                          document_root=settings.MEDIA_ROOT)

# urlpatterns += [
#     re_path(r'^(?!media/|static/).*$',
#             lambda request: redirect('/')),
# ]