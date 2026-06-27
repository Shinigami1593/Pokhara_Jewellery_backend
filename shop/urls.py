from django.urls import path
from .views import (
    BranchListView, BranchDetailView,
    CategoryListView,
    ProductListView, ProductDetailView,
    BlogPostListView, BlogPostDetailView,
    ContactMessageCreateView,
)

urlpatterns = [
    path('branches/', BranchListView.as_view(), name='branch-list'),
    path('branches/<int:pk>/', BranchDetailView.as_view(), name='branch-detail'),

    path('categories/', CategoryListView.as_view(), name='category-list'),

    path('products/', ProductListView.as_view(), name='product-list'),
    path('products/<slug:slug>/', ProductDetailView.as_view(), name='product-detail'),

    path('blog/', BlogPostListView.as_view(), name='blog-list'),
    path('blog/<slug:slug>/', BlogPostDetailView.as_view(), name='blog-detail'),

    path('contact/', ContactMessageCreateView.as_view(), name='contact-create'),
]