# pyrefly: ignore [missing-import]
from django.db import models

class Customer(models.Model):
    name = models.CharField(max_length=200, verbose_name="اسم العميل")
    phone = models.CharField(max_length=20, verbose_name="رقم الهاتف")
    address = models.TextField(verbose_name="العنوان")

    def __str__(self):
        return self.name
