from rest_framework import generics
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.mail import send_mail
from django.conf import settings
from .models import Branch, Category, Product, BlogPost, ContactMessage
from .serializers import (
    BranchSerializer, CategorySerializer,
    ProductListSerializer, ProductDetailSerializer,
    BlogPostListSerializer, BlogPostDetailSerializer,
    ContactMessageSerializer,
)


class BranchListView(generics.ListAPIView):
    queryset = Branch.objects.filter(is_active=True)
    serializer_class = BranchSerializer


class BranchDetailView(generics.RetrieveAPIView):
    queryset = Branch.objects.filter(is_active=True)
    serializer_class = BranchSerializer


class CategoryListView(generics.ListAPIView):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer


class ProductListView(generics.ListAPIView):
    """Supports filtering via query params: ?branch=<id>&category=<slug>&featured=true"""
    serializer_class = ProductListSerializer

    def get_queryset(self):
        queryset = Product.objects.filter(is_available=True)
        branch_id = self.request.query_params.get('branch')
        category_slug = self.request.query_params.get('category')
        featured = self.request.query_params.get('featured')

        if branch_id:
            queryset = queryset.filter(branch_id=branch_id)
        if category_slug:
            queryset = queryset.filter(category__slug=category_slug)
        if featured == 'true':
            queryset = queryset.filter(is_featured=True)

        return queryset

    def get_serializer_context(self):
        return {'request': self.request}


class ProductDetailView(generics.RetrieveAPIView):
    queryset = Product.objects.filter(is_available=True)
    serializer_class = ProductDetailSerializer
    lookup_field = 'slug'

    def get_serializer_context(self):
        return {'request': self.request}


class BlogPostListView(generics.ListAPIView):
    queryset = BlogPost.objects.filter(is_published=True)
    serializer_class = BlogPostListSerializer


class BlogPostDetailView(generics.RetrieveAPIView):
    queryset = BlogPost.objects.filter(is_published=True)
    serializer_class = BlogPostDetailSerializer
    lookup_field = 'slug'


class ContactMessageCreateView(APIView):
    def post(self, request):
        serializer = ContactMessageSerializer(data=request.data)
        if serializer.is_valid():
            contact_message = serializer.save()

            try:
                branch_name = contact_message.branch.name if contact_message.branch else "General Inquiry"
                send_mail(
                    subject=f"New Contact Message: {contact_message.subject or 'No subject'}",
                    message=(
                        f"From: {contact_message.name} <{contact_message.email}>\n"
                        f"Branch: {branch_name}\n\n"
                        f"{contact_message.message}"
                    ),
                    from_email=settings.DEFAULT_FROM_EMAIL,
                    recipient_list=[settings.EMAIL_HOST_USER],
                    fail_silently=True,
                )
            except Exception:
                pass

            return Response(
                {'success': True, 'message': 'Your message has been sent.'},
                status=status.HTTP_201_CREATED
            )
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)