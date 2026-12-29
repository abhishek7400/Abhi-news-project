from math import ceil

from django.db import models
from django.urls import reverse
from django.utils import timezone
from django.utils.text import slugify


class Category(models.Model):
    name = models.CharField(max_length=60, unique=True)
    slug = models.SlugField(max_length=70, unique=True)
    description = models.CharField(max_length=240, blank=True)
    accent_color = models.CharField(max_length=20, default='#c1121f')
    is_poster_layout = models.BooleanField(
        default=False,
        help_text='Use portrait 2:3 poster cards (ideal for movies).',
    )
    order = models.PositiveSmallIntegerField(default=0)

    class Meta:
        ordering = ['order', 'name']
        verbose_name_plural = 'Categories'

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('category', kwargs={'slug': self.slug})


class Article(models.Model):
    class Status(models.TextChoices):
        DRAFT = 'draft', 'Draft'
        PUBLISHED = 'published', 'Published'

    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=220, unique=True)
    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='articles',
    )
    summary = models.TextField(max_length=400)
    content = models.TextField(help_text='Separate paragraphs with a blank line.')
    image_path = models.CharField(
        max_length=255,
        help_text='Static path relative to static/, e.g. images/news1.jpg',
    )
    image_alt = models.CharField(max_length=200, blank=True)
    author = models.CharField(max_length=100, default='Abhi News Desk')
    is_featured = models.BooleanField(default=False)
    is_breaking = models.BooleanField(default=False)
    views_count = models.PositiveIntegerField(default=0)
    reading_time = models.PositiveSmallIntegerField(
        default=2,
        help_text='Estimated reading time in minutes.',
    )
    status = models.CharField(
        max_length=12,
        choices=Status.choices,
        default=Status.PUBLISHED,
    )
    published_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-published_at', '-id']
        indexes = [
            models.Index(fields=['status', '-published_at']),
            models.Index(fields=['category', 'status']),
        ]

    def __str__(self):
        return self.title

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title)[:200] or 'article'
            slug = base_slug
            counter = 1
            while Article.objects.exclude(pk=self.pk).filter(slug=slug).exists():
                counter += 1
                slug = f'{base_slug}-{counter}'
            self.slug = slug
        if not self.image_alt:
            self.image_alt = self.title
        word_count = len((self.content or '').split())
        if word_count > 0:
            self.reading_time = max(1, ceil(word_count / 190))
        super().save(*args, **kwargs)

    def get_absolute_url(self):
        return reverse('article_detail', kwargs={'slug': self.slug})

    @property
    def paragraphs(self):
        return [p.strip() for p in self.content.split('\n\n') if p.strip()]


class Comment(models.Model):
    article = models.ForeignKey(
        Article,
        on_delete=models.CASCADE,
        related_name='comments',
    )
    name = models.CharField(max_length=80)
    body = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'Comment by {self.name} on {self.article.title}'


class NewsletterSubscriber(models.Model):
    email = models.EmailField(unique=True)
    subscribed_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['-subscribed_at']

    def __str__(self):
        return self.email
