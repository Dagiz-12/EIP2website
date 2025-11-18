from django.shortcuts import render, get_object_or_404
from django.http import JsonResponse
from django.views.generic import TemplateView, ListView, DetailView
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from django.db.models import Q
from .models import *
import json


class HomeView(TemplateView):
    template_name = 'main/tailwind_home.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['program_categories'] = ProgramCategory.objects.all()
        context['team_members'] = TeamMember.objects.all()[:6]
        context['latest_news'] = News.objects.filter(is_published=True)[:4]
        context['org_info'] = OrganizationInfo.objects.first()
        context['featured_news'] = News.objects.filter(
            featured=True, is_published=True)[:2]
        return context


class AboutView(TemplateView):
    template_name = 'main/about.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['org_info'] = OrganizationInfo.objects.first()
        context['team_members'] = TeamMember.objects.all()
        context['leadership_team'] = TeamMember.objects.filter(
            is_leadership=True)
        return context


class ProgramsView(ListView):
    model = Program
    template_name = 'main/programs.html'
    context_object_name = 'programs'

    def get_queryset(self):
        return Program.objects.filter(is_active=True)

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['categories'] = ProgramCategory.objects.all()
        return context


class ProgramDetailView(DetailView):
    model = Program
    template_name = 'main/program_detail.html'
    context_object_name = 'program'


class NewsView(ListView):
    model = News
    template_name = 'main/news.html'
    context_object_name = 'news_list'
    paginate_by = 6

    def get_queryset(self):
        return News.objects.filter(is_published=True)


class NewsDetailView(DetailView):
    model = News
    template_name = 'main/news_detail.html'
    context_object_name = 'news'


class ResourcesView(TemplateView):
    template_name = 'main/resources.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['publications'] = Publication.objects.filter(is_published=True)
        context['galleries'] = Gallery.objects.filter(is_published=True)[:12]
        return context


class GetInvolvedView(TemplateView):
    template_name = 'main/get_involved.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['job_opportunities'] = JobOpportunity.objects.filter(
            is_active=True)
        return context


class ContactView(TemplateView):
    template_name = 'main/contact.html'


@require_http_methods(["POST"])
@csrf_exempt
def submit_contact(request):
    try:
        data = json.loads(request.body)
        name = data.get('name')
        email = data.get('email')
        subject = data.get('subject')
        message = data.get('message')

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )

        return JsonResponse({
            'success': True,
            'message': 'Thank you for your message! We will get back to you soon.'
        })
    except Exception as e:
        return JsonResponse({
            'success': False,
            'message': 'An error occurred. Please try again.'
        })


def search_content(request):
    query = request.GET.get('q', '')
    results = {
        'news': [],
        'programs': [],
        'publications': []
    }

    if query:
        results['news'] = News.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query),
            is_published=True
        )[:5]

        results['programs'] = Program.objects.filter(
            Q(title__icontains=query) | Q(short_description__icontains=query),
            is_active=True
        )[:5]

        results['publications'] = Publication.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query),
            is_published=True
        )[:5]

    return JsonResponse(results)


def load_more_news(request):
    offset = int(request.GET.get('offset', 0))
    limit = 3

    news = News.objects.filter(is_published=True)[offset:offset + limit]

    news_data = []
    for item in news:
        news_data.append({
            'id': item.id,
            'title': item.title,
            'excerpt': item.excerpt,
            'image_url': item.image.url if item.image else '',
            'created_at': item.created_at.strftime('%B %d, %Y'),
            'url': f'/news/{item.id}/'
        })

    return JsonResponse({
        'news': news_data,
        'has_more': News.objects.filter(is_published=True).count() > offset + limit
    })
