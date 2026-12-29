from django.contrib import admin

from .models import Article, Category, Comment, NewsletterSubscriber

admin.site.site_header = 'ABHI NEWS Administration'
admin.site.site_title = 'ABHI NEWS Admin'
admin.site.index_title = 'Newsroom Content Management'


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'order', 'accent_color', 'is_poster_layout')
    list_editable = ('order', 'is_poster_layout')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name', 'description')


@admin.register(Article)
class ArticleAdmin(admin.ModelAdmin):
    list_display = (
        'title',
        'category',
        'author',
        'status',
        'is_featured',
        'is_breaking',
        'views_count',
        'published_at',
    )
    list_filter = ('status', 'category', 'is_featured', 'is_breaking', 'published_at')
    list_editable = ('status', 'is_featured', 'is_breaking')
    search_fields = ('title', 'summary', 'content', 'author')
    prepopulated_fields = {'slug': ('title',)}
    date_hierarchy = 'published_at'
    readonly_fields = ('views_count', 'reading_time', 'updated_at')


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('name', 'article', 'created_at')
    list_filter = ('created_at',)
    search_fields = ('name', 'body', 'article__title')
    readonly_fields = ('created_at',)


@admin.register(NewsletterSubscriber)
class NewsletterSubscriberAdmin(admin.ModelAdmin):
    list_display = ('email', 'is_active', 'subscribed_at')
    list_filter = ('is_active', 'subscribed_at')
    list_editable = ('is_active',)
    search_fields = ('email',)
    readonly_fields = ('subscribed_at',)
