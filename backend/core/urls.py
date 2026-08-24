from django.urls import path
from .views import (
    api_root,
    ServiceListView,
    ProjectListView,
    ProjectDetailView,
    ProcessStepListView,
    TestimonialListView,
    CompanyStatListView,
    ContactInquiryCreateView,
)

app_name = 'core'

urlpatterns = [
    path('', api_root, name='api-root'),
    path('services/', ServiceListView.as_view(), name='service-list'),
    path('projects/', ProjectListView.as_view(), name='project-list'),
    path('projects/<str:lookup>/', ProjectDetailView.as_view(), name='project-detail'),
    path('process/', ProcessStepListView.as_view(), name='process-list'),
    path('testimonials/', TestimonialListView.as_view(), name='testimonial-list'),
    path('stats/', CompanyStatListView.as_view(), name='stat-list'),
    path('contact/', ContactInquiryCreateView.as_view(), name='contact-create'),
]
