from rest_framework import serializers
from .models import *
from django.contrib.auth.hashers import make_password

class RegistrationSerializer(serializers.ModelSerializer):
    cpassword = serializers.CharField(write_only=True)

    class Meta:
        model = Registration
        fields = ['email', 'username', 'password', 'cpassword']

    def validate(self, data):
        if data['password'] != data['cpassword']:
            raise serializers.ValidationError("Passwords do not match")
        return data

    def create(self, validated_data):
        validated_data.pop('cpassword')

        # password hash
        validated_data['password'] = make_password(validated_data['password'])

        return Registration.objects.create(**validated_data)


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = '__all__'

class CartItemSerializer(serializers.Serializer):
    product = ProductSerializer()
    quantity = serializers.IntegerField()
