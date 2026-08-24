from rest_framework import generics, permissions, filters
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework.reverse import reverse
from django_filters.rest_framework import DjangoFilterBackend
from django.shortcuts import get_object_or_404
from .models import Service, Project, ProcessStep, Testimonial, CompanyStat, ContactInquiry
from .serializers import (
    ServiceSerializer,
    ProjectSerializer,
    ProcessStepSerializer,
    TestimonialSerializer,
    CompanyStatSerializer,
    ContactInquirySerializer,
)


@api_view(['GET'])
@permission_classes([permissions.AllowAny])
def api_root(request, format=None):
    """
    Root API endpoint showing available endpoints and system status.
    """
    return Response({
        'status': 'online',
        'project': 'Charul Projects API',
        'admin': request.build_absolute_uri('/admin/'),
        'endpoints': {
            'services': reverse('core:service-list', request=request, format=format),
            'projects': reverse('core:project-list', request=request, format=format),
            'process': reverse('core:process-list', request=request, format=format),
            'testimonials': reverse('core:testimonial-list', request=request, format=format),
            'stats': reverse('core:stat-list', request=request, format=format),
            'contact': reverse('core:contact-create', request=request, format=format),
        }
    })


class ServiceListView(generics.ListAPIView):
    """
    GET /api/services/
    Returns active services ordered by display_order.
    """
    queryset = Service.objects.filter(is_active=True).order_by('display_order', 'id')
    serializer_class = ServiceSerializer
    permission_classes = [permissions.AllowAny]


class ProjectListView(generics.ListAPIView):
    """
    GET /api/projects/
    Returns active projects ordered by display_order.
    Supports filtering by category, is_featured and search.
    """
    queryset = Project.objects.filter(is_active=True).order_by('display_order', 'id')
    serializer_class = ProjectSerializer
    permission_classes = [permissions.AllowAny]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['category', 'is_featured', 'year']
    search_fields = ['title', 'category', 'location', 'scope', 'description']
    ordering_fields = ['display_order', 'year', 'created_at']


class ProjectDetailView(generics.RetrieveAPIView):
    """
    GET /api/projects/<lookup>/
    Retrieves a single active project by its slug or ID.
    """
    queryset = Project.objects.filter(is_active=True)
    serializer_class = ProjectSerializer
    permission_classes = [permissions.AllowAny]

    def get_object(self):
        lookup = self.kwargs.get('lookup')
        queryset = self.filter_queryset(self.get_queryset())
        
        # If numeric, attempt to match ID first
        if lookup.isdigit():
            obj = queryset.filter(id=int(lookup)).first()
            if obj:
                self.check_object_permissions(self.request, obj)
                return obj

        # Otherwise or if not found by numeric ID, match by slug
        obj = get_object_or_404(queryset, slug=lookup)
        self.check_object_permissions(self.request, obj)
        return obj


class ProcessStepListView(generics.ListAPIView):
    """
    GET /api/process/
    Returns active process steps ordered by display_order.
    """
    queryset = ProcessStep.objects.filter(is_active=True).order_by('display_order', 'id')
    serializer_class = ProcessStepSerializer
    permission_classes = [permissions.AllowAny]


class TestimonialListView(generics.ListAPIView):
    """
    GET /api/testimonials/
    Returns active testimonials ordered by display_order.
    """
    queryset = Testimonial.objects.filter(is_active=True).order_by('display_order', 'id')
    serializer_class = TestimonialSerializer
    permission_classes = [permissions.AllowAny]


class CompanyStatListView(generics.ListAPIView):
    """
    GET /api/stats/
    Returns active company statistics ordered by display_order.
    """
    queryset = CompanyStat.objects.filter(is_active=True).order_by('display_order', 'id')
    serializer_class = CompanyStatSerializer
    permission_classes = [permissions.AllowAny]


class ContactInquiryCreateView(generics.CreateAPIView):
    """
    POST /api/contact/
    Allows public users to submit contact inquiries.
    Public GET is disabled (returns 405 Method Not Allowed) to ensure privacy.
    """
    queryset = ContactInquiry.objects.none()
    serializer_class = ContactInquirySerializer
    permission_classes = [permissions.AllowAny]
