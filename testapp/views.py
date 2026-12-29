from django.contrib import messages
from django.core.paginator import Paginator
from django.db.models import F, Q
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.views.decorators.http import require_POST

from .forms import CommentForm, NewsletterForm
from .models import Article, Category, NewsletterSubscriber


def _published_articles():
    return Article.objects.filter(status=Article.Status.PUBLISHED).select_related('category')


def home_view(request):
    articles = _published_articles()
    featured_article = articles.filter(is_featured=True).first() or articles.first()

    secondary_articles = (
        articles.exclude(pk=featured_article.pk)[:3] if featured_article else []
    )
    trending_articles = articles.order_by('-views_count', '-published_at')[:5]

    news_articles = articles.filter(category__slug='news')[:4]
    movies_articles = articles.filter(category__slug='movies')[:4]
    sports_articles = articles.filter(category__slug='sports')[:4]

    context = {
        'featured_article': featured_article,
        'secondary_articles': secondary_articles,
        'trending_articles': trending_articles,
        'news_articles': news_articles,
        'movies_articles': movies_articles,
        'sports_articles': sports_articles,
        'newsletter_form': NewsletterForm(),
        'active_nav': 'home',
    }
    return render(request, 'testapp/index.html', context)


def category_view(request, slug):
    category = get_object_or_404(Category, slug=slug)
    sort = request.GET.get('sort', 'latest')
    if sort not in ('latest', 'popular'):
        sort = 'latest'

    qs = _published_articles().filter(category=category)
    if sort == 'popular':
        qs = qs.order_by('-views_count', '-published_at')
    else:
        qs = qs.order_by('-published_at', '-id')

    lead_article = qs.first() if not request.GET.get('page') or request.GET.get('page') == '1' else None
    remaining_qs = qs.exclude(pk=lead_article.pk) if (lead_article and not category.is_poster_layout) else qs

    paginator = Paginator(remaining_qs, 8)
    page_obj = paginator.get_page(request.GET.get('page'))

    context = {
        'category': category,
        'lead_article': None if category.is_poster_layout else lead_article,
        'page_obj': page_obj,
        'total_count': qs.count(),
        'sort': sort,
        'active_nav': category.slug,
        'newsletter_form': NewsletterForm(),
    }
    return render(request, 'testapp/category.html', context)


def movies_view(request):
    return category_view(request, slug='movies')


def sports_view(request):
    return category_view(request, slug='sports')


def news_view(request):
    return category_view(request, slug='news')


def article_detail_view(request, slug):
    article = get_object_or_404(
        Article.objects.select_related('category'),
        slug=slug,
        status=Article.Status.PUBLISHED,
    )

    if request.method == 'POST':
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.article = article
            comment.save()
            messages.success(request, 'Thank you! Your comment has been posted.')
            return redirect(f'{article.get_absolute_url()}#comments')
    else:
        Article.objects.filter(pk=article.pk).update(views_count=F('views_count') + 1)
        article.refresh_from_db(fields=['views_count'])
        comment_form = CommentForm()

    related_articles = (
        _published_articles()
        .filter(category=article.category)
        .exclude(pk=article.pk)[:3]
    )
    comments = article.comments.all()

    context = {
        'article': article,
        'related_articles': related_articles,
        'comments': comments,
        'comment_form': comment_form,
        'active_nav': article.category.slug,
    }
    return render(request, 'testapp/article_detail.html', context)


def search_view(request):
    query = request.GET.get('q', '').strip()
    results_qs = _published_articles().none()

    if query:
        results_qs = _published_articles().filter(
            Q(title__icontains=query)
            | Q(summary__icontains=query)
            | Q(content__icontains=query)
            | Q(author__icontains=query)
            | Q(category__name__icontains=query)
        ).distinct()

    paginator = Paginator(results_qs, 9)
    page_obj = paginator.get_page(request.GET.get('page'))

    suggested_articles = _published_articles().order_by('-views_count')[:4] if not results_qs.exists() else []

    context = {
        'query': query,
        'page_obj': page_obj,
        'total_count': results_qs.count() if query else 0,
        'suggested_articles': suggested_articles,
        'active_nav': 'search',
    }
    return render(request, 'testapp/search.html', context)


@require_POST
def newsletter_subscribe_view(request):
    is_ajax = request.headers.get('X-Requested-With') == 'XMLHttpRequest'
    email = request.POST.get('email', '').strip().lower()
    next_url = request.POST.get('next') or request.META.get('HTTP_REFERER') or '/'
    if not next_url.startswith('/'):
        next_url = '/'

    if email and NewsletterSubscriber.objects.filter(email=email).exists():
        msg = "You're already subscribed to the ABHI NEWS daily briefing."
        if is_ajax:
            return JsonResponse({'ok': True, 'status': 'duplicate', 'message': msg})
        messages.info(request, msg)
        return redirect(next_url)

    form = NewsletterForm({'email': email})
    if form.is_valid():
        form.save()
        msg = 'Welcome aboard! You are now subscribed to ABHI NEWS daily updates.'
        if is_ajax:
            return JsonResponse({'ok': True, 'status': 'subscribed', 'message': msg})
        messages.success(request, msg)
        return redirect(next_url)

    msg = 'Please enter a valid email address to subscribe.'
    if is_ajax:
        return JsonResponse({'ok': False, 'status': 'invalid', 'message': msg}, status=400)
    messages.error(request, msg)
    return redirect(next_url)
