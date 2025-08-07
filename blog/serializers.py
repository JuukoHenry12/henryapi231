from rest_framework import serializers
from .models import BlogPost, UserModel


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserModel
        fields = ['id', 'username', 'email']
        read_only_fields = ['id']
        extra_kwargs = {
            'username': {'required': True, 'max_length': 30},
            'email': {'required': True, 'max_length': 254}
        }
        # You can add more validation or customization here if needed


class BlogPostSerializer(serializers.ModelSerializer):
    class Meta:
        model = BlogPost
        fields = ['id', 'title', 'content', 'publish_date', 'author']
        read_only_fields = ['id', 'publish_date']
        extra_kwargs = {
            'title': {'required': True, 'max_length': 100},
            'content': {'required': True, 'max_length': 20},
            'author': {'required': True}  # Optional, as it will be auto-generated

        }
        # You can add more validation or customization here if needed