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
from django.views.generic import CreateView, UpdateView, DeleteView
# pyrefly: ignore [missing-import]
from django.contrib import messages

from .models import Customer
from .forms import CustomerForm

# ==========================================
# Class-Based Views (الطريقة الحديثة)
# ==========================================

# كلاس لعرض قائمة العملاء - مفتوح لجميع المستخدمين المسجلين
# الإضافة تتطلب صلاحية add_customer (تُفحص داخل get/post)
class CustomerListCreateView(LoginRequiredMixin, CreateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'customers/customer_list.html'
    success_url = reverse_lazy('customer_list')

    def post(self, request, *args, **kwargs):
        # فحص صلاحية الإضافة عند الـ POST فقط
        if not request.user.has_perm('customers.add_customer'):
            messages.error(request, "عذراً، لا تملك الصلاحية لإضافة عميل جديد.")
            return redirect('customer_list')
        return super().post(request, *args, **kwargs)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['customers'] = Customer.objects.all().order_by('-id')
        return context

# كلاس لتعديل بيانات العميل
class CustomerUpdateView(LoginRequiredMixin, PermissionRequiredMixin, UpdateView):
    model = Customer
    form_class = CustomerForm
    template_name = 'customers/customer_form.html'
    success_url = reverse_lazy('customer_list')
    permission_required = 'customers.change_customer'

    def handle_no_permission(self):
        messages.error(self.request, "عذراً، لا تملك الصلاحية لتعديل بيانات العميل.")
        return redirect('customer_list')

# كلاس لحذف العميل
class CustomerDeleteView(LoginRequiredMixin, PermissionRequiredMixin, DeleteView):
    model = Customer
    template_name = 'customers/customer_confirm_delete.html'
    success_url = reverse_lazy('customer_list')
    permission_required = 'customers.delete_customer'

    def handle_no_permission(self):
        messages.error(self.request, "عذراً، لا تملك الصلاحية لحذف بيانات العميل.")
        return redirect('customer_list')


# ==========================================
# API View - يعيد بيانات العملاء بصيغة JSON
# ==========================================

def customers_api(request):
    """API endpoint - يعيد قائمة جميع العملاء بصيغة JSON"""
    if not request.user.is_authenticated:
        return JsonResponse({'error': 'يجب تسجيل الدخول أولاً'}, status=401)

    customers = Customer.objects.all().order_by('-id').values(
        'id', 'name', 'phone', 'address'
    )
    data = {
        'count': customers.count(),
        'customers': list(customers)
    }
    return JsonResponse(data, json_dumps_params={'ensure_ascii': False})


# ==========================================
# Function-Based Views (الطريقة القديمة - معطلة)
# ==========================================
'''
@login_required
def customer_list(request):
    customers = Customer.objects.all().order_by('-created_at')
    form = CustomerForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('customer_list')
    return render(request, 'customers/customer_list.html', {'customers': customers, 'form': form})

@login_required
def customer_edit(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    form = CustomerForm(request.POST or None, instance=customer)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('customer_list')
    return render(request, 'customers/customer_form.html', {'form': form})

@login_required
def customer_delete(request, pk):
    customer = get_object_or_404(Customer, pk=pk)
    if request.method == 'POST':
        customer.delete()
        return redirect('customer_list')
    return render(request, 'customers/customer_confirm_delete.html', {'customer': customer})
'''
