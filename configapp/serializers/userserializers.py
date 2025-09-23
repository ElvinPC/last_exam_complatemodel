from configapp.models import *
from rest_framework import serializers
from django.core.cache import cache
from django.contrib.auth.hashers import make_password
import random


class UserSerializers(serializers.ModelSerializer):
    is_active = serializers.BooleanField(read_only=True)
    is_teacher = serializers.BooleanField(read_only=True)
    is_student = serializers.BooleanField(read_only=True)

    class Meta:
        model = User
        fields = ['phone_number', 'email', 'password',
                  'is_teacher', 'is_student', 'is_active']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        email = validated_data.get("email")
        cached_password = cache.get(f"{email}_password")

        if validated_data.get("password"):
            validated_data["password"] = make_password(validated_data["password"])
        elif cached_password:
            validated_data["password"] = make_password(cached_password)
            cache.delete(f"{email}_password")
        else:
            default_pass = str(random.randint(1000, 9999))
            validated_data["password"] = make_password(default_pass)

        return super().create(validated_data)

    def update(self, instance, validated_data):
        password = validated_data.pop('password', None)
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        if password:
            instance.set_password(password)
        instance.save()
        return instance


class PasswordUpdateSerializer(serializers.Serializer):
    password = serializers.CharField(write_only=True, min_length=4)
