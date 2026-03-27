from django.shortcuts import render, get_object_or_404, redirect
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