from django.shortcuts import render
from django.http import HttpResponse
from .models import BlogPost, UserModel
from .serializers import BlogPostSerializer, UserSerializer
from rest_framework.response import Response
from rest_framework import generics,status


class UserModelList(generics.ListCreateAPIView):
    """
    API view to retrieve and create users.
    """
    queryset = UserModel.objects.all()
    serializer_class = UserSerializer

    def delete(self, request, *args, **kwargs):
        """
        Delete all users.
        """
        self.queryset.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    
class UserModelDetail(generics.RetrieveUpdateDestroyAPIView):
    """
    API view to retrieve, update or delete a user.
    """
    queryset = UserModel.objects.all()
    serializer_class =UserSerializer

    def delete(self, request, *args, **kwargs):
        """
        Delete a specific user.
        """
        return super().delete(request, *args, **kwargs)

class BlogPostList(generics.ListCreateAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer

    def delete(self, request, *args, **kwargs):
        """
        Delete all blog posts.
        """
        self.queryset.delete()
        return Response(status=204)
    

class BlogPostDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = BlogPost.objects.all()
    serializer_class = BlogPostSerializer

    def delete(self, request, *args, **kwargs):
        """
        Delete a specific blog post.
        """
        return super().delete(request, *args, **kwargs)
    
