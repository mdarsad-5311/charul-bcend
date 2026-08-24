from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase
from rest_framework import status
from .models import Service, Project, ProcessStep, Testimonial, CompanyStat, ContactInquiry


class ModelTests(TestCase):
    def test_service_creation_and_str(self):
        service = Service.objects.create(
            number="01",
            title="Turnkey Projects",
            description="Complete project management.",
            display_order=1,
        )
        self.assertEqual(str(service), "01 - Turnkey Projects")

    def test_project_slug_auto_generation(self):
        project = Project.objects.create(
            title="Sample Hospital Project",
            category="Commercial",
            location="Nashik",
            year=2024,
            scope="Turnkey",
        )
        self.assertEqual(project.slug, "sample-hospital-project")
        self.assertIn("Sample Hospital Project (2024) - Commercial", str(project))

    def test_process_step_creation(self):
        step = ProcessStep.objects.create(
            number="01",
            title="Consultation",
            description="Initial discussion",
            display_order=1,
        )
        self.assertEqual(str(step), "01 - Consultation")

    def test_testimonial_creation(self):
        testimonial = Testimonial.objects.create(
            quote="Excellent work on our site.",
            client_name="John Doe",
            company="Acme Corp",
        )
        self.assertIn("Excellent work", str(testimonial))

    def test_company_stat_creation(self):
        stat = CompanyStat.objects.create(
            value="20+",
            label="Years on site",
            display_order=1,
        )
        self.assertEqual(str(stat), "20+ - Years on site")

    def test_contact_inquiry_creation(self):
        inquiry = ContactInquiry.objects.create(
            name="Alice",
            email="alice@example.com",
            phone="+919876543210",
            message="Interested in turnkey contracting.",
        )
        self.assertEqual(inquiry.status, ContactInquiry.Status.NEW)
        self.assertIn("Inquiry from Alice", str(inquiry))


class ServiceAPITests(APITestCase):
    def setUp(self):
        self.active_1 = Service.objects.create(
            number="01",
            title="Active Service 1",
            description="Desc 1",
            display_order=2,
            is_active=True,
        )
        self.active_2 = Service.objects.create(
            number="02",
            title="Active Service 2",
            description="Desc 2",
            display_order=1,
            is_active=True,
        )
        self.inactive = Service.objects.create(
            number="03",
            title="Inactive Service",
            description="Desc 3",
            display_order=3,
            is_active=False,
        )

    def test_get_services_list(self):
        url = reverse('core:service-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Should only return 2 active services
        self.assertEqual(len(response.data), 2)
        # Should be ordered by display_order: active_2 (order 1) then active_1 (order 2)
        self.assertEqual(response.data[0]['number'], '02')
        self.assertEqual(response.data[1]['number'], '01')


class ProjectAPITests(APITestCase):
    def setUp(self):
        self.p1 = Project.objects.create(
            title="Dr. Shah Hospital",
            slug="dr-shah-hospital",
            category="Commercial",
            location="Yeola",
            year=2019,
            scope="Turnkey · Construction management",
            description="A working hospital.",
            is_featured=True,
            display_order=1,
            is_active=True,
        )
        self.p2 = Project.objects.create(
            title="Lava Cast Works",
            slug="lava-cast-works",
            category="Industrial",
            location="Sinnar MIDC",
            year=2021,
            scope="General contracting",
            description="Steel framed foundry.",
            is_featured=False,
            display_order=2,
            is_active=True,
        )
        self.inactive_project = Project.objects.create(
            title="Hidden Project",
            slug="hidden-project",
            category="Residential",
            location="Nashik",
            year=2020,
            scope="Consultancy",
            is_active=False,
            display_order=3,
        )

    def test_get_projects_list(self):
        url = reverse('core:project-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        # Inactive project must be excluded
        self.assertEqual(len(response.data), 2)

    def test_get_project_detail_by_slug(self):
        url = reverse('core:project-detail', kwargs={'lookup': 'dr-shah-hospital'})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], "Dr. Shah Hospital")
        self.assertEqual(response.data['category'], "Commercial")

    def test_get_project_detail_by_id(self):
        url = reverse('core:project-detail', kwargs={'lookup': str(self.p1.id)})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], "Dr. Shah Hospital")

    def test_get_inactive_project_returns_404(self):
        url = reverse('core:project-detail', kwargs={'lookup': 'hidden-project'})
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_404_NOT_FOUND)

    def test_project_filter_by_category(self):
        url = reverse('core:project-list') + '?category=Industrial'
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], "Lava Cast Works")


class ProcessAPITests(APITestCase):
    def setUp(self):
        ProcessStep.objects.create(
            number="01",
            title="Consultation",
            description="Deep dive into vision",
            display_order=1,
            is_active=True,
        )
        ProcessStep.objects.create(
            number="99",
            title="Archived Step",
            description="Not active",
            display_order=99,
            is_active=False,
        )

    def test_get_process_list(self):
        url = reverse('core:process-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], "Consultation")


class StatsAPITests(APITestCase):
    def setUp(self):
        CompanyStat.objects.create(
            value="20+",
            label="Years on site",
            display_order=1,
            is_active=True,
        )
        CompanyStat.objects.create(
            value="0",
            label="Draft Stat",
            display_order=2,
            is_active=False,
        )

    def test_get_stats_list(self):
        url = reverse('core:stat-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['value'], "20+")


class TestimonialsAPITests(APITestCase):
    def setUp(self):
        Testimonial.objects.create(
            quote="Top quality contracting.",
            client_name="Mr. Patil",
            company="Patil Enterprises",
            display_order=1,
            is_active=True,
        )
        Testimonial.objects.create(
            quote="Draft review.",
            is_active=False,
            display_order=2,
        )

    def test_get_testimonials_list(self):
        url = reverse('core:testimonial-list')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['quote'], "Top quality contracting.")


class ContactInquiryAPITests(APITestCase):
    def test_create_contact_inquiry_success(self):
        url = reverse('core:contact-create')
        payload = {
            "name": "Jane Smith",
            "email": "jane@example.com",
            "phone": "+91 942 227 2181",
            "company": "Smith Build Ltd",
            "message": "We have an upcoming industrial facility in Nashik.",
        }
        response = self.client.post(url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertEqual(ContactInquiry.objects.count(), 1)
        inquiry = ContactInquiry.objects.first()
        self.assertEqual(inquiry.name, "Jane Smith")
        self.assertEqual(inquiry.status, ContactInquiry.Status.NEW)

    def test_create_contact_inquiry_validation_failure(self):
        url = reverse('core:contact-create')
        # Missing required name and message, invalid email
        payload = {
            "name": "   ",
            "email": "not-an-email",
            "message": "",
        }
        response = self.client.post(url, payload, format='json')
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('name', response.data)
        self.assertIn('email', response.data)
        self.assertIn('message', response.data)

    def test_get_contact_inquiries_disallowed(self):
        # Security test: public GET /api/contact/ must not be allowed
        url = reverse('core:contact-create')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_405_METHOD_NOT_ALLOWED)


class APIRootTests(APITestCase):
    def test_get_root_url(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'online')
        self.assertIn('endpoints', response.data)
        self.assertIn('admin', response.data)

    def test_get_api_root_url(self):
        url = reverse('core:api-root')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['status'], 'online')
        self.assertIn('services', response.data['endpoints'])
