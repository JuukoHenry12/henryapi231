from django.urls import path
from .views import BlogPostList, BlogPostDetail, UserModelList, UserModelDetail

urlpatterns = [ 

    # User-related endpoints
    path('users/', UserModelList.as_view(), name='user-list'),
    path('users/<int:pk>/', UserModelDetail.as_view(), name='user-detail'),
    path('users/<int:pk>/delete/', UserModelDetail.as_view(), name='user-delete'),
    path('users/delete/', UserModelList.as_view(), name='user-delete-all'),
    # Blog post-related endpoints
    path('blogposts/', BlogPostList.as_view(), name='blog-list'),
    path('blogposts/<int:pk>/', BlogPostDetail.as_view(), name='blog-detail'),
    path('blogposts/<int:pk>/delete/', BlogPostDetail.as_view(), name='blog-delete'),
    path('blogposts/delete/', BlogPostList.as_view(), name='blog-delete-all'),
]