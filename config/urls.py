# pyrefly: ignore [missing-import]
from django.contrib import admin
# pyrefly: ignore [missing-import]
from django.urls import path, include
from customers.views import CustomerListCreateView, CustomerUpdateView, CustomerDeleteView, customers_api
from delivery.views import deliveries_api as delivery_api_view
# pyrefly: ignore [missing-import]
from django.conf import settings
# pyrefly: ignore [missing-import]
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', CustomerListCreateView.as_view(), name='customer_list'),
    path('edit/<int:pk>/', CustomerUpdateView.as_view(), name='customer_edit'),
    path('delete/<int:pk>/', CustomerDeleteView.as_view(), name='customer_delete'),
    path('api/customers/', customers_api, name='customers_api'),
    path('api/delivery/', delivery_api_view, name='delivery_api'),
    path('delivery/', include('delivery.urls')),
    path('accounts/', include('accounts.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
