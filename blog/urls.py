from django.urls import path
from .views import BlogListView,BlogDetailView

# FIX: Created missing blog/urls.py file
# The main urls.py has: path('', include('blog.urls'))
# But the blog/urls.py file was missing, causing issues
# This file defines URL patterns for the blog app

urlpatterns = [
    path('post/<int:pk>/', BlogDetailView.as_view(), name='post_detail'), # new
    path('', BlogListView.as_view(), name='home'),  # Maps root URL to BlogListView
]
