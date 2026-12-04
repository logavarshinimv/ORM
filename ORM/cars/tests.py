from django.test import TestCase
from django.urls import reverse

from .models import Car


class CarInventoryTests(TestCase):
    def test_inventory_page_lists_saved_cars(self):
        Car.objects.create(
            make='Toyota',
            model='Corolla',
            year=2024,
            color='Blue',
            price='24500.00',
            quantity=2,
        )

        response = self.client.get(reverse('cars:car_list'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, '2024 Toyota Corolla')
        self.assertContains(response, 'Blue')

    def test_car_form_saves_car_and_redirects_to_inventory(self):
        response = self.client.post(
            reverse('cars:car_add'),
            {
                'make': 'Honda',
                'model': 'Civic',
                'year': 2023,
                'color': 'Black',
                'price': '22000.00',
                'quantity': 1,
            },
        )

        self.assertRedirects(response, reverse('cars:car_list'))
        self.assertTrue(
            Car.objects.filter(make='Honda', model='Civic').exists()
        )
