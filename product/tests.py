from django.test import TestCase
from django.urls import reverse

from .models import Product


class ProductViewSetTestCase(TestCase):
    def setUp(self):
        self.product1 = Product.objects.create(
            title="Мороженое",
            category="Десерт",
            price="10.50"
        )
        self.product2 = Product.objects.create(
            title="Шоколад",
            category="Сладости",
            price="25.00",
            archived=True
        )

    def test_get_list_products(self):
        """Проверка получения списка продуктов"""
        response = self.client.get(reverse("product:product-list"))
        self.assertEqual(200, response.status_code)

        data = response.json()
        self.assertIn("count", data)
        self.assertIn("next", data)
        self.assertIn("previous", data)
        self.assertIn("results", data)

        self.assertEqual(data["count"], 2)
        self.assertEqual(len(data["results"]), 2)

        product = data["results"][0]
        self.assertIn("id", product)
        self.assertIn("title", product)
        self.assertIn("category", product)
        self.assertIn("price", product)
        self.assertIn("archived", product)
        self.assertIn("created_at", product)

    def test_filter_by_archived(self):
        """Проверка фильтрации по archived"""
        url = reverse("product:product-list")
        response = self.client.get(url, {"archived": "true"})
        data = response.json()
        self.assertEqual(data["count"], 1)
        self.assertEqual(data["results"][0]["title"], self.product2.title)

        response = self.client.get(url, {"archived": "false"})
        data = response.json()
        self.assertEqual(data["count"], 1)
        self.assertEqual(data["results"][0]["title"], self.product1.title)

    def test_search_products(self):
        """Проверка поиска"""
        url = reverse("product:product-list")
        response = self.client.get(url, {"search": "Морож"})
        data = response.json()
        self.assertEqual(data["count"], 1)
        self.assertEqual(data["results"][0]["title"], self.product1.title)
