from django.db import migrations, models


class Migration(migrations.Migration):
    """
    إضافة حقل الحالة (status) مجدداً لجدول التوصيل
    مع خيارات عربية لتوافق متطلبات المشروع
    """

    dependencies = [
        ('delivery', '0002_remove_delivery_order_details_remove_delivery_status_and_more'),
    ]

    operations = [
        migrations.AddField(
            model_name='delivery',
            name='status',
            field=models.CharField(
                choices=[
                    ('pending',   'قيد الانتظار'),
                    ('on_way',    'في الطريق'),
                    ('delivered', 'تم التوصيل'),
                    ('cancelled', 'ملغي'),
                ],
                default='pending',
                max_length=20,
                verbose_name='حالة التوصيل',
            ),
        ),
    ]
