"""
URL configuration for movieplatform project.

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
from django.urls import path,include
from django.conf import settings
from django.conf.urls.static import static
from movies import views   # or your main app

urlpatterns = [
    path('admin/', admin.site.urls),

    # HOME PAGE
   
]


# from django.conf import *
# from django.conf.urls.static import static
# from django.http import HttpResponse


urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('movies.urls')),   
     path('', views.home, name='home'),
    path('movies/', include('movies.urls')),
    path('admin-panel/', include('movies.urls')),
    path('users/', include('movies.urls')),
    path('delete-user/<int:id>/', include('movies.urls')),
    path('add-category/', include('movies.urls')),
    path('manage-movies/', include('movies.urls')),
    path('view-users/', include('movies.urls')),
    path('movies/<int:movie_id>/', include('movies.urls')),
    path('movies/list/', include('movies.urls')),
    path('movies/create/', include('movies.urls')),  
    path('movies/update/<int:movie_id>/', include('movies.urls')),
    path('movie/', views.movie_list, name='movie_home'),

]



# def home(request):
#     return HttpResponse("Home Page")
# def home(request):
#     return HttpResponse('movies/')

# urlpatterns = [
#     path('', home),
#     path('admin/', admin.site.urls),
#     path('movies/', include('movies.urls')),
#     path('',home, name='home'),
#     path('movies/', include('movies.urls'), name='movies'),

# ]

# urlpatterns = [
#     path('admin/', admin.site.urls),
    
# ] +  static(settings.MEDIA_URL,document_root = settings.MEDIA_ROOT)