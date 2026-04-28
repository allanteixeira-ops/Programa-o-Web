"""
URL configuration for calendario project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from calendarioApp.views import index, new_evento, editar_evento,deletar_evento, editar_tipo,deletar_tipo, new_nivel,editar_nivel,deletar_nivel

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name = 'index'),
    path('new_evento', new_evento, name = 'new_evento'),
    path('editar_evento/<str:id_evento>', editar_evento, name = 'editar_evento'),
    path('deletar_evento/<int:id_evento>/', deletar_evento, name='deletar_evento'),
    path('editar_tipo/<str:id_tipo>', editar_tipo, name = 'editar_tipo'),
    path('deletar_tipo/<int:id_tipo>/', deletar_tipo, name='deletar_tipo'),
    path('new_nivel', new_nivel, name = 'new_nivel'),
    path('editar_nivel/<str:id_nivel>', editar_nivel, name = 'editar_nivel'),
    path('deletar_nivel/<int:id_nivel>/', deletar_nivel, name='deletar_nivel'),

]
