from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
from .models import Article


def archive(request):
    return render(request, 'archive.html', {"posts": Article.objects.all()})


def get_article(request, article_id):
    post = get_object_or_404(Article, id=article_id)
    return render(request, 'article.html', {"post": post})


def create_post(request):
    error = ""

    if request.method == "POST":
        title = request.POST.get("title", "").strip()
        text = request.POST.get("text", "").strip()

        if not title or not text:
            error = "Заполните все поля"
        elif Article.objects.filter(title=title).exists():
            error = "Статья с таким названием уже существует"
        else:
            author = request.user if request.user.is_authenticated else None

            if author is None:
                error = "Нужно войти в систему"
            else:
                Article.objects.create(
                    title=title,
                    text=text,
                    author=author
                )
                return redirect('/')

    return render(request, 'create_post.html', {"error": error})


def register_user(request):
    error = ""

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "").strip()

        if not username or not email or not password:
            error = "Заполните все поля"
        elif User.objects.filter(username=username).exists():
            error = "Пользователь с таким именем уже существует"
        else:
            User.objects.create_user(username=username, email=email, password=password)
            return redirect('/login/')

    return render(request, 'register.html', {"error": error})


def login_user(request):
    error = ""

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "").strip()

        if not username or not password:
            error = "Заполните все поля"
        else:
            user = authenticate(request, username=username, password=password)

            if user is None:
                error = "Нет аккаунта с таким сочетанием никнейма и пароля"
            else:
                login(request, user)
                return redirect('/')

    return render(request, 'login.html', {"error": error})