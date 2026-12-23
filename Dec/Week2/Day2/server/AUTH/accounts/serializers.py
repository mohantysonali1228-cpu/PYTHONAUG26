
from rest_framework import serializers
from django.contrib.auth.models import User
from django.contrib.auth.validators import UnicodeUsernameValidator


class RegisterSerializer(serializers.ModelSerializer):

    username = serializers.CharField(
        validators=[],
        max_length=150
    )

    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password']

    def validate_username(self, value):

        value = " ".join(value.strip().split())

        if User.objects.filter(username__iexact=value).exists():
            raise serializers.ValidationError(
                "Username already exists. Try another username."
            )

        return value

    def create(self, validated_data):

        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )

        return user
