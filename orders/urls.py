from django.urls import path
from . import views

app_name = 'orders'

urlpatterns = [
    path('create/', views.order_create, name='create'),
    path('created/<int:order_id>/', views.order_created, name='created'),
    path('history/', views.order_history, name='history'),
    path('detail/<int:order_id>/', views.order_detail, name='detail'),
]