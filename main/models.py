from django.db import models
from django.core.validators import MinValueValidator, MaxValueValidator
from ckeditor.fields import RichTextField  # For rich text editing


class OrganizationInfo(models.Model):
    name = models.CharField(max_length=200, default="EIP Ethiopia")
    description = models.TextField(
        default="Empowering Ethiopian Communities through sustainable development initiatives.")
    mission = models.TextField(
        default="Our mission is to create sustainable development solutions that empower Ethiopian communities through education, healthcare, and economic empowerment.")
    vision = models.TextField(
        default="Our vision is a prosperous Ethiopia where every community has access to basic needs and opportunities for growth.")
    email = models.EmailField(default="info@eipethiopia.org")
    phone = models.CharField(max_length=20, default="+251 11 123 4567")
    address = models.TextField(default="Addis Ababa, Ethiopia")
    logo = models.ImageField(upload_to='logos/', null=True, blank=True)

    class Meta:
        verbose_name_plural = "Organization Information"


class ProgramCategory(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    icon = models.CharField(max_length=50, default="fas fa-hands-helping")
    order = models.IntegerField(default=0)

    class Meta:
        ordering = ['order']
        verbose_name_plural = "Program Categories"

    def __str__(self):
        return self.name


class Program(models.Model):
    category = models.ForeignKey(
        ProgramCategory, on_delete=models.CASCADE, related_name='programs')
    title = models.CharField(max_length=200)
    short_description = models.TextField(default="this project aims to ...")
    detailed_description = RichTextField()
    image = models.ImageField(upload_to='programs/')
    icon = models.CharField(max_length=50, default='fas fa-hands-helping')
    is_active = models.BooleanField(default=True)
    order = models.IntegerField(default=0)
    start_date = models.DateField(blank=True, null=True)
    end_date = models.DateField(blank=True, null=True)
    location = models.CharField(max_length=100, default="Various Regions")

    class Meta:
        ordering = ['order', 'title']

    def __str__(self):
        return self.title


class TeamMember(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    bio = models.TextField()
    photo = models.ImageField(upload_to='team/')
    email = models.EmailField(blank=True)
    linkedin = models.URLField(blank=True)
    order = models.IntegerField(default=0)
    is_leadership = models.BooleanField(default=False)

    class Meta:
        ordering = ['order']


class News(models.Model):
    title = models.CharField(max_length=200)
    content = RichTextField()
    excerpt = models.TextField(max_length=200, blank=True)
    image = models.ImageField(upload_to='news/')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    is_published = models.BooleanField(default=True)
    featured = models.BooleanField(default=False)
    tags = models.CharField(max_length=200, blank=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "News"

    def __str__(self):
        return self.title


class Publication(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    file = models.FileField(upload_to='publications/')
    publication_date = models.DateField()
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ['-publication_date']


class Gallery(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='gallery/')
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Galleries"


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']


class JobOpportunity(models.Model):
    title = models.CharField(max_length=200)
    description = RichTextField()
    requirements = RichTextField()
    location = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    application_deadline = models.DateField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name_plural = "Job Opportunities"
