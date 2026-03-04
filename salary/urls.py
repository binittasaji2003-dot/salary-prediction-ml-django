from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('slr/', views.slr_predict, name='slr'),
    path('mlr/', views.mlr_predict, name='mlr'),
    path('pr/', views.pr_predict, name='pr'),

    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
]