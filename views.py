from django.shortcuts import render, redirect, get_object_or_404
from .models import Category, Medicine, Doctor, Appointment, LabTest, Order
from django.contrib.auth.decorators import login_required
from django.db.models import Q
from django.contrib.auth import get_user_model

User = get_user_model()

def home(request):
    categories = Category.objects.all()[:12]
    medicines = Medicine.objects.all()[:12]
    return render(request, 'home.html', {'categories': categories, 'medicines': medicines})

def category_view(request, id):
    category = get_object_or_404(Category, id=id)
    medicines = Medicine.objects.filter(category=category)
    return render(request, 'category.html', {'category': category, 'medicines': medicines})

def medicine_detail(request, id):
    medicine = get_object_or_404(Medicine, id=id)
    return render(request, 'medicine_detail.html', {'medicine': medicine})

def search(request):
    q = request.GET.get('q', '')
    medicines = Medicine.objects.filter(Q(name__icontains=q) | Q(description__icontains=q)) if q else []
    return render(request, 'search_results.html', {'medicines': medicines, 'q': q})

@login_required
def add_to_cart(request, id):
    medicine = get_object_or_404(Medicine, id=id)
    Order.objects.create(user=request.user, medicine=medicine, quantity=1, total_price=medicine.price)
    return redirect('cart')

@login_required
def cart(request):
    orders = Order.objects.filter(user=request.user)
    return render(request, 'cart.html', {'orders': orders})

def book_appointment(request):
    doctors = Doctor.objects.all()
    return render(request, 'appointments.html', {'doctors': doctors})

def lab_tests(request):
    tests = LabTest.objects.all()
    return render(request, 'lab_tests.html', {'tests': tests})
