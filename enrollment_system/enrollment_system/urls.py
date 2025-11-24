"""
URL configuration for enrollment_system project.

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
from django.urls import path, include   
from django.conf import settings
from django.conf.urls.static import static
from django.views.generic import RedirectView

urlpatterns = [
    # path('admin/', admin.site.urls),
    # path('login/', include('enrollment_form.urls')),  # Your login URL
    # path('register/', include('enrollment_form.urls')),  # Your register URL
    # path('profile/', include('enrollment_form.urls')),  # Your profile URL
    path('', include('enrollment_form.urls')),  # Redirect to login page by default
    # path(' ', RedirectView.as_view(url='login/', permanent=True)),
]

# Serve media files in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)