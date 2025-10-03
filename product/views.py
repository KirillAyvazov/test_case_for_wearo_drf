import logging

from rest_framework.viewsets import ModelViewSet
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend

from .serializers import ProductSerializer
from .models import Product


logger = logging.getLogger('product')


class ProductViewSet(ModelViewSet):
    queryset = Product.objects.all().order_by('created_at')
    serializer_class = ProductSerializer

    filter_backends = [SearchFilter, DjangoFilterBackend, OrderingFilter]
    search_fields = ["title", "category", "description"]
    filterset_fields = ["title", "category", "price", "archived"]
    ordering_fields = ["title", "category", "price", "created_at"]

    def list(self, request, *args, **kwargs):
        """
        Получить список всех продуктов.

        Поддерживает:
        - Поиск по названию, категории и описанию  - поле search
        - Фильтрацию (точное совпадение) по атрибутам title, category, price, archived
        - Сортировку по атрибутам title, category, price, created_at
        - Пагинацию - параметр page
        """
        return super().list(request, *args, **kwargs)

    def create(self, request, *args, **kwargs):
        """
        Создать новый продукт.

        Обязательные поля: title, category, price.
        """
        logger.info(f"Создание товара пользователем: {request.data.get('title')}")
        return super().create(request, *args, **kwargs)

    def retrieve(self, request, *args, **kwargs):
        """
        Получить детали одного продукта по UUID.
        """
        return super().retrieve(request, *args, **kwargs)

    def update(self, request, *args, **kwargs):
        """
        Полное обновление продукта.

        Требуется передать все обязательные поля: title, category, price..
        """
        return super().update(request, *args, **kwargs)

    def partial_update(self, request, *args, **kwargs):
        """
        Частичное обновление продукта (например, только price или archived).
        """
        return super().partial_update(request, *args, **kwargs)

    def destroy(self, request, *args, **kwargs):
        """
        Удалить продукт (жёсткое удаление) по его id.

        Внимание: восстановление невозможно!
        """
        logger.info(f"Удаление товара пользователем: {request.data.get('title')}")
        return super().destroy(request, *args, **kwargs)
