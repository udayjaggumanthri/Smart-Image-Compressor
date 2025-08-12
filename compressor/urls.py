from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_image, name='upload_image'),
    path('image/<int:pk>/', views.image_detail, name='image_detail'),
    path('gallery/', views.image_list, name='image_list'),
    path('batch/<str:ids>/', views.batch_results, name='batch_results'),
]
