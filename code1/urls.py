from django.urls import path
from . import views



urlpatterns = [
    path('', views.dashboard, name='dashboard'),  # 👈 Dashboard Home
    path('code-blue/', views.code_blue_form, name='code_blue'),
    path('success/', views.success, name='success'),
    path('code-pink/', views.code_pink_form_view, name='code_pink_form'),
    path('code-yellow/', views.code_yellow_assessment_view, name='code_yellow_form'),


]
