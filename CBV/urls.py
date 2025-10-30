from django.urls import path
from .views import *

urlpatterns = [
    path('', test, name='test'),
    path('list', ProductList.as_view(), name='list'),
    path('detail/<int:pk>', ProductDetail.as_view(), name='detail'),
    path('create/', ProductCreate.as_view(), name='create'),
    path('delete/<int:pk>', ProductDelete.as_view(), name='delete'),
    path('edit/<int:pk>', ProductEdit.as_view(), name='edit'),
    
]
