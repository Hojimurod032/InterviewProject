import re

from rest_framework import serializers
from rest_framework.exceptions import ValidationError
from rest_framework.serializers import ModelSerializer

from apps.models import ContactMessage


class ContactSerializer(ModelSerializer):
    class Meta:
        model = ContactMessage
        fields = ['full_name', 'phone_number', 'email', 'desc']

    def validate_full_name(self, value):
        if len(value) < 3:
            raise ValidationError("Имя слишком короткое!")
        return value

    def validate_phone_number(self, value):
        if not re.match(r'^\+?\d{9,15}$', value):
            raise ValidationError("Неверный формат номера телефона!")
        return value

    def validate_email(self, value):
        if "mail.ru" in value:
            raise ValidationError("Почта mail.ru не принимается!")
        return value
