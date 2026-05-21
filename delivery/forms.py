# pyrefly: ignore [missing-import]
from django import forms
from .models import Delivery, Product

class DeliveryForm(forms.ModelForm):
    class Meta:
        model = Delivery
        fields = ['customer_name', 'address', 'phone', 'status']
        labels = {
            'customer_name': 'اسم العميل',
            'address': 'العنوان',
            'phone': 'الهاتف',
            'status': 'حالة التوصيل',
        }
        widgets = {
            'customer_name': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
        }

class ProductForm(forms.ModelForm):
    class Meta:
        model = Product
        fields = ['name', 'description', 'price', 'quantity', 'image']
        labels = {
            'name': 'اسم المنتج',
            'description': 'الوصف',
            'price': 'السعر',
            'quantity': 'الكمية',
            'image': 'صورة المنتج',
        }
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'price': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01'}),
            'quantity': forms.NumberInput(attrs={'class': 'form-control'}),
            'image': forms.FileInput(attrs={'class': 'form-control'}),
        }
