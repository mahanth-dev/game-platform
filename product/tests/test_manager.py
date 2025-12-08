from product.models import Product, Package
from django.test import TestCase
from product.models import Product, Package


class TestProductManager(TestCase):
    def setUp(self):
        self.p = Product.objects.create(name="Test Product")
        Package.objects.create(product=self.p, price=20, duration=30)
        Package.objects.create(product=self.p, price=10, duration=15)


    def test_min_price(self):
        product = Product.objects.list().first()
        self.assertEqual(product.min_price, 10,10)
