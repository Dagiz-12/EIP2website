from django.urls import path
from . import views

urlpatterns = [
    path('', views.HomeView.as_view(), name='home'),
    path('about/', views.AboutView.as_view(), name='about'),
    path('programs/', views.ProgramsView.as_view(), name='programs'),
    path('programs/<int:pk>/', views.ProgramDetailView.as_view(),
         name='program_detail'),
    path('news/', views.NewsView.as_view(), name='news'),
    path('news/<int:pk>/', views.NewsDetailView.as_view(), name='news_detail'),
    path('resources/', views.ResourcesView.as_view(), name='resources'),
    path('get-involved/', views.GetInvolvedView.as_view(), name='get_involved'),
    path('contact/', views.ContactView.as_view(), name='contact'),
    path('search/', views.search_content, name='search'),
    path('contact/submit/', views.submit_contact, name='submit_contact'),
    path('news/load-more/', views.load_more_news, name='load_more_news'),
]
