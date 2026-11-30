from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from .models import Car


class CarListView(ListView):
    model = Car
    template_name = 'cars/car_list.html'
    context_object_name = 'cars'


class CarCreateView(CreateView):
    model = Car
    fields = ['make', 'model', 'year', 'color', 'price', 'quantity']
    template_name = 'cars/car_form.html'
    success_url = reverse_lazy('cars:car_list')
