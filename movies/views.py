
# Create your views here.
# from django.shortcuts import render
# from django.conf import settings
# import requests
# from django.http import JsonResponse




# def landing_page(request):
#     category = request.GET.get('category', 'popular')

    # API_KEY = settings.TMDB_API_KEY
    # base_url = 'https://api.themoviedb.org/3/movie/popular?api_key=your_api_key'
    # url = f"{base_url}{category}?api_key={API_KEY}"
    # response = requests.get(url, timeout=10)
    # data = response.json().get('results', [])
    # return render(request, "movies/landing_page.html" , {'movies': data, 'category': category})



# def movies(request):

#     api_key = "YOUR_TMDB_API_KEY"

#     url = url = "https://api.themoviedb.org/3/movie/popular?api_key=PASTE_YOUR_KEY"


#     params = {
#         "api_key": api_key,
#         "language": "en-US",
#         "page": 1
#     }

#     try:
#         response = requests.get(url, params=params, timeout=10)
#         response.raise_for_status()   # Raises error for 4xx/5xx

#         data = response.json()
#         return JsonResponse(data)

#     except requests.exceptions.RequestException as e:
#         return JsonResponse(
#             {"error": str(e)},
#             status=500
#         )

from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from .models import Category, Movie
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponse

def home(request):
    return HttpResponse("Welcome to Movie Platform")

def home(request):
    return render(request, 'home.html')

def register(request):
    return render(request, 'register.html')

def login(request):
    return render(request, 'login.html')
    


@login_required
@staff_member_required

@login_required
def admin_dashboard(request):
    return render(request, "dashboard.html")


@login_required
def add_category(request):
    if request.method == "POST":
        name = request.POST["name"]
        Category.objects.create(name=name)
        return redirect("dashboard")

    return render(request, "add_category.html")


@login_required
def manage_movies(request):
    movies = Movie.objects.all()

    if request.method == "POST":
        title = request.POST["title"]
        category_id = request.POST["category"]
        category = Category.objects.get(id=category_id)

        Movie.objects.create(title=title, category=category)
        return redirect("movies")

    categories = Category.objects.all()
    return render(request, "movie.html", {
        "movies": movies,
        "categories": categories
    })


@login_required
def view_users(request):
    users = User.objects.all()
    return render(request, "admin/users.html", {"users": users})


@login_required
def delete_user(request, id):
    User.objects.get(id=id).delete()
    return redirect("users")


from .models import Movie


def movie_list(request):

    movies = Movie.objects.all().order_by('-created_at')

    return render(request, 'movies/movie.html', {
        'movies': movies
    })

def profile(request):
    return render(request, 'profile.html')