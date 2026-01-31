# from django.urls import path
# from . import views


# urlpatterns = [
#     path('', views.movie_list, name='movie_list'),
#     path('<int:pk>/', views.movie_detail, name='movie_detail'),

#     path('add/', views.movie_create, name='movie_add'),
#     path('<int:pk>/edit/', views.movie_update, name='movie_edit'),
#     path('<int:pk>/delete/', views.movie_delete, name='movie_delete'),
# ]

# from django.urls import path
# from . import views

# urlpatterns = [
#     path('', views.movie_list, name='movie_list'),
#     path('<int:pk>/', views.movie_detail, name='movie_detail'),
# ]
# from django.shortcuts import redirect

# def home(request):
#     return redirect('movies/')

# from django.urls import path
# from . views import landing_page




# urlpatterns = [
#     path('', landing_page, name='landing_page')
    # path('response/', views.home),



# urlpatterns = [
#     path('', views.movie_list, name='home'),
#     path('movie/<int:pk>/', views.movie_detail, name='detail'),
#     path('add/', views.add_movie, name='add_movie'),
#     path('edit/<int:pk>/', views.add_movie, name='add_movie'),
#     # path('register/', views.register, name='register'),
    # path('search/', views.search, name='search'),
# ]

from django.urls import path
from . import views

urlpatterns = [
    path("admin-panel/", views.admin_dashboard, name="dashboard"),
    path("add-category/", views.add_category, name="add_category"),
    path("movies/", views.manage_movies, name="movies"),
    path("users/", views.view_users, name="users"),
    # path('users/', views.user_list, name='users_list'),
    path("delete-user/<int:id>/", views.delete_user, name="delete_user"),
    path('register/', views.register, name='register'),
    path('profile/', views.profile, name='profile'),
    # path('users/', views.user_list, name='user_list'),
    path('', views.home, name='home'),
    path('login/', views.login, name='login'),
    path('movies/', views.movie_list, name='movie_list'),
    path("admin-panel/", views.admin_dashboard, name="dashboard"),
    

]

