from django.shortcuts import render
from rest_framework.response import Response
from rest_framework import status, generics
from rest_framework.views import APIView
from .serializers import *
from rest_framework.permissions import IsAuthenticated
from .models import*
from rest_framework.pagination import PageNumberPagination
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.viewsets import ModelViewSet

class PaginatorClass(PageNumberPagination):
    page_size = 4


class DeptView(generics.ListCreateAPIView):
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Debt.objects.filter(shop = self.request.user)

    serializer_class = DebtSerialzier
    pagination_class = PaginatorClass
    filter_backends = [DjangoFilterBackend, OrderingFilter, SearchFilter]
    filterset_fields = ['status', 'created_at']
    ordering_fields = ['created_at', 'paid_at']
    search_fields = ['caption', 'customer_name']

    def perform_create(self, serializer):
        serializer.save(shop = self.request.user)
    
        


class DeptDetailView(generics.RetrieveUpdateDestroyAPIView):
    permission_classes =[IsAuthenticated]
    serializer_class = DebtSerialzier

    def get_queryset(self):
        return Debt.objects.filter(shop = self.request.user)


    

class ProductViewSet(ModelViewSet):
    permission_classes = [IsAuthenticated]
    serializer_class = ProductSerializer

    def get_queryset(self):
        return Product.objects.filter(shop = self.request.user)

    def perform_create(self, serializer):
        serializer.save(shop = self.request.user)

    