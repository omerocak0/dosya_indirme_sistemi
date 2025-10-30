from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='anasayfa'),  # index.html üzerinden ana sayfa
    path('tum_programlar/', views.tum_programlar, name='tum_programlar'),
    path('program/<int:program_id>/', views.program_detay, name='program_detay'),
    path('kategoriler/', views.kategoriler, name='kategoriler'),
    path('kategori/<int:kategori_id>/', views.kategori_detay, name='kategori_detay'),
]
