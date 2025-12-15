from django.urls import path
from .views import (
    BidCreateAPI,
    ServicesListAPI,
    ProjectListAPI,
    FounderListAPI,
    TeamListAPI,
    LogoListAPI, NewsListAPI,
)

urlpatterns = [
    path('bids/', BidCreateAPI.as_view(), name='bid-create'),

    path('logo/', LogoListAPI.as_view(), name='logo-list'),
    path('services/', ServicesListAPI.as_view(), name='services-list'),
    path('projects/', ProjectListAPI.as_view(), name='project-list'),
    path('founders/', FounderListAPI.as_view(), name='founder-list'),
    path('team/', TeamListAPI.as_view(), name='team-list'),
    path('news/', NewsListAPI.as_view(), name='news-list')
]
