from rest_framework import serializers
from .models import StockMovement, Sale, SaleItem

class StockMovementSerializer(serializers.ModelSerializer):
    class Meta:
        model = StockMovement
        fields = "__all__"

    def validate(self, data):
        product = data["product"]
        movement_type = data["movement_type"]
        quantity = data["quantity"]

        if movement_type == "OUT" and product.quantity < quantity:
            raise serializers.ValidationError("Not enough stock available.")
        return data

    def create(self, validated_data):
        movement = StockMovement.objects.create(**validated_data)
        product = movement.product

        if movement.movement_type == "IN":
            product.quantity += movement.quantity
        else:
            product.quantity -= movement.quantity

        product.save()
        return movement


class SaleItemSerializer(serializers.ModelSerializer):
    class Meta:
        model = SaleItem
        fields = "__all__"


class SaleSerializer(serializers.ModelSerializer):
    items = SaleItemSerializer(many=True, read_only=True)

    class Meta:
        model = Sale
        fields = "__all__"