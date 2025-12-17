from django.urls import path
from . import views

app_name = 'products'

urlpatterns = [
    path('', views.product_list, name='list'),
    path('<slug:category_slug>/', views.product_list, name='category'),
    path('<slug:category_slug>/<slug:product_slug>/', views.product_detail, name='detail'),
    path('review/add/<int:product_id>/', views.add_review, name='add_review'),
    path('review/<int:review_id>/delete/', views.delete_review, name='delete_review'),
]