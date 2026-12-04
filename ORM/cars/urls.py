from django.urls import path

from .views import CarCreateView, CarListView

app_name = 'cars'

urlpatterns = [
    path('', CarListView.as_view(), name='car_list'),
    path('cars/add/', CarCreateView.as_view(), name='car_add'),
]
