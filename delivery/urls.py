# pyrefly: ignore [missing-import]
from django.urls import path
# pyrefly: ignore [missing-import]
from . import views

urlpatterns = [
    # مسارات التوصيل
    path('', views.DeliveryListCreateView.as_view(), name='delivery_list'),
    path('edit/<int:pk>/', views.DeliveryUpdateView.as_view(), name='delivery_edit'),
    path('delete/<int:pk>/', views.DeliveryDeleteView.as_view(), name='delivery_delete'),
    path('api/', views.deliveries_api, name='deliveries_api'),

    # مسارات المنتجات
    path('products/', views.ProductListView.as_view(), name='product_list'),
    path('products/add/', views.ProductCreateView.as_view(), name='product_add'),
    path('products/edit/<int:pk>/', views.ProductUpdateView.as_view(), name='product_edit'),
    path('products/delete/<int:pk>/', views.ProductDeleteView.as_view(), name='product_delete'),
    path('products/<int:pk>/', views.ProductDetailView.as_view(), name='product_detail'),
]