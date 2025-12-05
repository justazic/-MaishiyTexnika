from django.urls import path
from .views import hamma_texnikalar, filter_mahsulotlar, mahsulot_detail

urlpatterns = [
    path('', hamma_texnikalar, name='home'), 
    path('filter/<int:kat_id>/', filter_mahsulotlar, name='filter'), 
    path('detail/<int:pk>/', mahsulot_detail, name='detail'),
]