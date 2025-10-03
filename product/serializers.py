from rest_framework import serializers


from .models import Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "title", "category", "sizes", "description", "price", "created_at", "archived"]
        read_only_fields = ["id", "created_at"]
