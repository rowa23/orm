from django.urls import path
from configapp.views import CategoryAPI, ProductAPI, SupplierAPI


urlpatterns = [
path('categories/', CategoryAPI.as_view()),
path('suppliers/', SupplierAPI.as_view()),
path('products/', ProductAPI.as_view()),
]

