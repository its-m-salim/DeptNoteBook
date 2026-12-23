from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import DeptView, DeptDetailView, ProductViewSet

router = DefaultRouter()
router.register('products', ProductViewSet, basename='product')

urlpatterns = [
    path('debts/', DeptView.as_view()),
    path('debts/<int:pk>/', DeptDetailView.as_view()),
    path('', include(router.urls)),
]