from django.contrib import admin
from django.urls import path  # Esta é a linha que estava faltando
from django.conf import settings
from django.conf.urls.static import static
from app_principalPROJETO_ODS import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.login_view, name='login'),
    path('cadastro/', views.cadastro_view, name='cadastro'),
    path('salvar-pecs/', views.salvar_pecs, name='salvar_pecs'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('logout/', views.logout_view, name='logout_view'),
] + static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)