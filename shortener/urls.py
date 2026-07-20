from django.urls import path
from . import views

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),

    path('', views.link_list, name='link_list'),
    path('add/', views.add_link, name='add_link'),
    path('delete/<int:pk>/', views.delete_link, name='delete_link'),

    path('<str:short_code>/', views.redirect_link, name='redirect_link'),
]