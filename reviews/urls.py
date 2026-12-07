from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('review/<int:pk>/', views.review_detail, name='review_detail'),
    path('review/new/', views.ReviewCreateView.as_view(), name='review_create'),
    path('review/<int:pk>/edit/', views.ReviewUpdateView.as_view(), name='review_update'),
    path('review/<int:pk>/delete/', views.ReviewDeleteView.as_view(), name='review_delete'),
    path('comment/<int:pk>/delete/', views.comment_delete, name='comment_delete'),
    path('signup/', views.signup, name='signup'),
]