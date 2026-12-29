from django.urls import path

from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('news/', views.news_view, name='news'),
    path('movies/', views.movies_view, name='movies'),
    path('sports/', views.sports_view, name='sports'),
    path('category/<slug:slug>/', views.category_view, name='category'),
    path('article/<slug:slug>/', views.article_detail_view, name='article_detail'),
    path('search/', views.search_view, name='search'),
    path('newsletter/subscribe/', views.newsletter_subscribe_view, name='newsletter_subscribe'),
]
