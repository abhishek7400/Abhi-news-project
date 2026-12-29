from pathlib import Path

from django.conf import settings
from django.core.management import call_command
from django.test import TestCase
from django.urls import reverse

from .models import Article, Category, Comment, NewsletterSubscriber


class AbhiNewsPortalTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        call_command('seed_news', verbosity=0)

    def test_seed_creates_categories_and_valid_images(self):
        self.assertEqual(Category.objects.count(), 3)
        self.assertEqual(Article.objects.count(), 12)

        static_dir = Path(settings.BASE_DIR) / 'static'
        for article in Article.objects.all():
            image_file = static_dir / article.image_path
            self.assertTrue(image_file.is_file(), f'Missing image: {article.image_path}')

    def test_seed_is_idempotent(self):
        call_command('seed_news', verbosity=0)
        self.assertEqual(Category.objects.count(), 3)
        self.assertEqual(Article.objects.count(), 12)

    def test_home_page_renders_sections(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'testapp/index.html')
        self.assertContains(response, 'ABHI')
        self.assertContains(response, 'Latest News')
        self.assertContains(response, 'Movies Spotlight')
        self.assertContains(response, 'Sports Arena')

    def test_category_routes_and_sorting(self):
        for route_name in ('news', 'movies', 'sports'):
            response = self.client.get(reverse(route_name))
            self.assertEqual(response.status_code, 200)
            self.assertTemplateUsed(response, 'testapp/category.html')

        popular_resp = self.client.get(reverse('news'), {'sort': 'popular'})
        self.assertEqual(popular_resp.status_code, 200)
        self.assertEqual(popular_resp.context['sort'], 'popular')

        movies_resp = self.client.get(reverse('category', kwargs={'slug': 'movies'}))
        self.assertEqual(movies_resp.status_code, 200)
        self.assertContains(movies_resp, 'card--poster')

    def test_article_detail_increments_views_and_accepts_comment(self):
        article = Article.objects.first()
        initial_views = article.views_count

        response = self.client.get(article.get_absolute_url())
        self.assertEqual(response.status_code, 200)
        article.refresh_from_db()
        self.assertEqual(article.views_count, initial_views + 1)

        post_resp = self.client.post(
            article.get_absolute_url(),
            {'name': 'Aarav', 'body': 'Great breakdown of this story!'},
            follow=True,
        )
        self.assertEqual(post_resp.status_code, 200)
        self.assertTrue(Comment.objects.filter(article=article, name='Aarav').exists())
        self.assertContains(post_resp, 'Great breakdown of this story!')

    def test_comment_validation_rejects_short_inputs(self):
        article = Article.objects.first()
        resp = self.client.post(
            article.get_absolute_url(),
            {'name': 'A', 'body': 'Hi'},
        )
        self.assertEqual(resp.status_code, 200)
        self.assertFalse(Comment.objects.filter(article=article).exists())
        self.assertContains(resp, 'at least 2 characters')
        self.assertContains(resp, 'at least 5 characters')

    def test_search_returns_matches_and_empty_state(self):
        hit = self.client.get(reverse('search'), {'q': 'cricket'})
        self.assertEqual(hit.status_code, 200)
        self.assertGreaterEqual(hit.context['total_count'], 1)
        self.assertContains(hit, 'Cricket')

        miss = self.client.get(reverse('search'), {'q': 'zzznonexistenttopic'})
        self.assertEqual(miss.status_code, 200)
        self.assertEqual(miss.context['total_count'], 0)
        self.assertContains(miss, 'No matching stories found')

    def test_newsletter_subscribe_form_and_ajax(self):
        url = reverse('newsletter_subscribe')

        # Valid AJAX signup
        resp = self.client.post(
            url,
            {'email': 'Reader@Example.com'},
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(resp.status_code, 200)
        self.assertTrue(resp.json()['ok'])
        self.assertEqual(resp.json()['status'], 'subscribed')
        self.assertTrue(NewsletterSubscriber.objects.filter(email='reader@example.com').exists())

        # Duplicate AJAX signup
        dup = self.client.post(
            url,
            {'email': 'reader@example.com'},
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(dup.status_code, 200)
        self.assertEqual(dup.json()['status'], 'duplicate')

        # Invalid AJAX signup
        bad = self.client.post(
            url,
            {'email': 'not-an-email'},
            HTTP_X_REQUESTED_WITH='XMLHttpRequest',
        )
        self.assertEqual(bad.status_code, 400)
        self.assertFalse(bad.json()['ok'])

        # Standard form POST redirects cleanly
        std = self.client.post(url, {'email': 'newsfan@example.com', 'next': '/news/'})
        self.assertRedirects(std, '/news/')

    def test_custom_404_page(self):
        response = self.client.get('/article/does-not-exist/')
        self.assertEqual(response.status_code, 404)
        self.assertTemplateUsed(response, '404.html')
