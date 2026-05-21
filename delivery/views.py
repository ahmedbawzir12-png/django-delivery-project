# pyrefly: ignore [missing-import]
from django.shortcuts import render, redirect, get_object_or_404
# pyrefly: ignore [missing-import]
from django.http import JsonResponse
# pyrefly: ignore [missing-import]
from django.contrib.auth.decorators import login_required
# pyrefly: ignore [missing-import]
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
# pyrefly: ignore [missing-import]
from django.urls import reverse_lazy
# pyrefly: ignore [missing-import]
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
# pyrefly: ignore [missing-import]
from django.contrib import messages

from .models import Delivery, Product
from .forms import DeliveryForm, ProductForm

# ==========================================
# Class-Based Views (الطريقة الحديثة)
# ==========================================

# كلاس لعرض قائمة التوصيلات - مفتوح لجميع المستخدمين المسجلين
# الإضافة تتطلب صلاحية add_delivery (تُفحص داخل post)
class DeliveryListCreateView(LoginRequiredMixin, CreateView):
    model = Delivery
    form_class = DeliveryForm
    template_name = 'delivery/delivery.html'
    success_url = reverse_lazy('delivery_list')

    def post(self, request, *args, **kwargs):
        # فحص صلاحية الإضافة عند الـ POST فقط
        if not request.user.has_perm('delivery.add_delivery'):
            messages.error(request, "عذراً، لا تملك الصلاحية لإضافة توصيل جديد.")
            return redirect('delivery_list')
        return super().post(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['deliveries'] = Delivery.objects.all().order_by('-id')
        return context

# كلاس لتعديل بيانات التوصيل
class DeliveryUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Delivery
    form_class = DeliveryForm
    template_name = 'delivery/delivery_form.html'
    success_url = reverse_lazy('delivery_list')
    permission_required = 'delivery.change_delivery'

    def handle_no_permission(self):
        messages.error(self.request, "عذراً، لا تملك الصلاحية لتعديل بيانات التوصيل.")
        return redirect('delivery_list')

# كلاس لحذف التوصيل
class DeliveryDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Delivery
    template_name = 'delivery/delivery_confirm_delete.html'
    success_url = reverse_lazy('delivery_list')
    permission_required = 'delivery.delete_delivery'

    def handle_no_permission(self):
        messages.error(self.request, "عذراً، لا تملك الصلاحية لحذف بيانات التوصيل.")
        return redirect('delivery_list')


# ====================================================
# API View - يعيد بيانات التوصيل بصيغة JSON
# الرابط: GET /delivery/api/  أو  GET /api/delivery/
# ====================================================

def deliveries_api(request):
    """
    API Endpoint لجدول التوصيل.
    يعيد جميع التوصيلات بصيغة JSON مع الحقول المهمة.
    يتطلب تسجيل الدخول.
    """
    # 1. التحقق من أن المستخدم مسجل دخوله
    if not request.user.is_authenticated:
        return JsonResponse(
            {'error': 'يجب تسجيل الدخول أولاً', 'status_code': 401},
            status=401
        )

    # 2. جلب جميع التوصيلات مرتبة من الأحدث للأقدم
    deliveries_qs = Delivery.objects.all().order_by('-id')

    # 3. تحويل كل توصيل إلى dictionary منظم
    deliveries_list = []
    for delivery in deliveries_qs:
        deliveries_list.append({
            'id':            delivery.id,
            'customer_name': delivery.customer_name,
            'phone':         delivery.phone,
            'address':       delivery.address,
            'status':        delivery.status,
            'age':           delivery.age,
            'status_display': delivery.get_status_display(),  # النص العربي للحالة
        })

    # 4. بناء الاستجابة النهائية
    response_data = {
        'success': True,
        'count':   len(deliveries_list),
        'data':    deliveries_list,
    }

    # 5. إعادة البيانات بصيغة JSON مع دعم العربية
    return JsonResponse(response_data, json_dumps_params={'ensure_ascii': False, 'indent': 2})


# ==========================================
# Function-Based Views (الطريقة القديمة - معطلة)
# ==========================================
'''
@login_required
def delivery_list(request):
    deliveries = Delivery.objects.all().order_by('-created_at')
    form = DeliveryForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('delivery_list')
    return render(request, 'delivery/delivery.html', {'deliveries': deliveries, 'form': form})

@login_required
def delivery_edit(request, pk):
    delivery = get_object_or_404(Delivery, pk=pk)
    form = DeliveryForm(request.POST or None, instance=delivery)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('delivery_list')
    return render(request, 'delivery/delivery_form.html', {'form': form})

@login_required
def delivery_delete(request, pk):
    delivery = get_object_or_404(Delivery, pk=pk)
    if request.method == 'POST':
        delivery.delete()
        return redirect('delivery_list')
    return render(request, 'delivery/delivery_confirm_delete.html', {'delivery': delivery})
'''


# ====================================================
# Product Class-Based Views (نظام إدارة المنتجات)
# ====================================================

# 1. عرض قائمة المنتجات (مفتوح للجميع)
class ProductListView(ListView):
    model = Product
    template_name = 'delivery/product_list.html'
    context_object_name = 'products'

# 2. تفاصيل المنتج (مفتوح للجميع)
class ProductDetailView(DetailView):
    model = Product
    template_name = 'delivery/product_detail.html'
    context_object_name = 'product'

# 3. إضافة منتج جديد (يتطلب تسجيل الدخول وصلاحية add_product)
class ProductCreateView(LoginRequiredMixin, PermissionRequiredMixin, CreateView):
    model = Product
    form_class = ProductForm
    template_name = 'delivery/product_form.html'
    success_url = reverse_lazy('product_list')
    permission_required = 'delivery.add_product'

    def form_valid(self, form):
        messages.success(self.request, "تم إضافة المنتج بنجاح!")
        return super().form_valid(form)

    def handle_no_permission(self):
        messages.error(self.request, "عذراً، لا تملك صلاحية إضافة منتجات جديدة.")
        return redirect('product_list')

# 4. تعديل منتج (يتطلب تسجيل الدخول وصلاحية change_product)
class ProductUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Product
    form_class = ProductForm
    template_name = 'delivery/product_form.html'
    success_url = reverse_lazy('product_list')
    permission_required = 'delivery.change_product'

    def form_valid(self, form):
        messages.success(self.request, "تم تحديث بيانات المنتج بنجاح!")
        return super().form_valid(form)

    def handle_no_permission(self):
        messages.error(self.request, "عذراً، لا تملك صلاحية تعديل هذا المنتج.")
        return redirect('product_list')

# 5. حذف منتج (يتطلب تسجيل الدخول وصلاحية delete_product)
class ProductDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Product
    template_name = 'delivery/product_confirm_delete.html'
    success_url = reverse_lazy('product_list')
    permission_required = 'delivery.delete_product'

    def delete(self, request, *args, **kwargs):
        messages.success(self.request, "تم حذف المنتج بنجاح!")
        return super().delete(request, *args, **kwargs)

    def handle_no_permission(self):
        messages.error(self.request, "عذراً، لا تملك صلاحية حذف هذا المنتج.")
        return redirect('product_list')

