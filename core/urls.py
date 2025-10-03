# core/urls.py
from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),

    # Autenticación
    path('login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='inicio'), name='logout'),
    path('registro/', views.registro, name='registro'),

    # Funcionalidades principales
    path('diagnostico/', views.diagnostico, name='diagnostico'),
    path('panel/', views.panel_progreso, name='panel_progreso'),
    path('tutor/', views.tutor, name='tutor'),
    path('certificado/', views.generar_certificado, name='generar_certificado'),
]

