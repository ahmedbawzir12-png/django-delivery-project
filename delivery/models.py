# pyrefly: ignore [missing-import]
from django.db import models

class Delivery(models.Model):
    # خيارات حالة التوصيل
    STATUS_CHOICES = [
        ('pending', 'قيد الانتظار'),
        ('on_way', 'في الطريق'),
        ('delivered', 'تم التوصيل'),
        ('cancelled', 'ملغي'),
    ]

    customer_name = models.CharField(max_length=200, verbose_name="اسم العميل")
    address = models.TextField(verbose_name="العنوان")
    phone = models.CharField(max_length=20, verbose_name="رقم الهاتف")
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending',
        verbose_name="حالة التوصيل"
    )
    age = models.IntegerField(verbose_name="عمر العميل", blank=True, null=True)

    def __str__(self):
        return f"توصيل لـ {self.customer_name}"

    class Meta:
        verbose_name = "توصيل"
        verbose_name_plural = "التوصيلات"
        ordering = ['-id']


class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="اسم المنتج")
    description = models.TextField(verbose_name="وصف المنتج", blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="السعر")
    quantity = models.IntegerField(verbose_name="الكمية")
    image = models.ImageField(upload_to='products/', blank=True, null=True, verbose_name="صورة المنتج")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "منتج"
        verbose_name_plural = "المنتجات"
        ordering = ['-id']

