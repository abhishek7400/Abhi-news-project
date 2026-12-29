from django.utils import timezone

from .models import Article, Category


def portal_context(request):
    """Provide global navigation categories, breaking ticker items, and edition date."""
    try:
        nav_categories = list(Category.objects.all())
        breaking_articles = list(
            Article.objects.filter(
                status=Article.Status.PUBLISHED,
                is_breaking=True,
            ).select_related('category')[:6]
        )
        if not breaking_articles:
            breaking_articles = list(
                Article.objects.filter(
                    status=Article.Status.PUBLISHED,
                ).select_related('category')[:4]
            )
    except Exception:
        # Keep pages safe before initial migrations run.
        nav_categories = []
        breaking_articles = []

    return {
        'nav_categories': nav_categories,
        'breaking_articles': breaking_articles,
        'current_date': timezone.localtime(timezone.now()),
    }
