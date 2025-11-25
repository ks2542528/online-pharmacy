from django.contrib import admin
from .models import Category, Medicine, Doctor, Appointment, LabTest, Order
admin.site.register(Category)
admin.site.register(Medicine)
admin.site.register(Doctor)
admin.site.register(Appointment)
admin.site.register(LabTest)
admin.site.register(Order)
