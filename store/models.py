from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=200, verbose_name="اسم العميل")
    email = models.EmailField(max_length=200, blank=True, null=True, verbose_name="البريد الإلكتروني")
    phone = models.CharField(max_length=20, verbose_name="رقم الهاتف")
    address = models.TextField(verbose_name="العنوان")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الإضافة")

    def __str__(self):
        return self.name
