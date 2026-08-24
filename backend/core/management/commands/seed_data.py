from django.core.management.base import BaseCommand
from core.models import Service, Project, ProcessStep, Testimonial, CompanyStat


class Command(BaseCommand):
    help = 'Seeds database with initial live website data for Charul Projects'

    def handle(self, *args, **options):
        self.stdout.write(self.style.NOTICE('Seeding Charul Projects website data...'))

        # 1. Services
        services_data = [
            {
                'number': '01',
                'title': 'Turnkey Projects',
                'description': (
                    'Project management from the inception of an idea right through to '
                    'operation and maintenance of the finished asset.'
                ),
                'display_order': 1,
            },
            {
                'number': '02',
                'title': 'Management Consultancy',
                'description': (
                    "Our core discipline. We read the client's need, then configure "
                    'the exact combination of services that delivers the outcome.'
                ),
                'display_order': 2,
            },
            {
                'number': '03',
                'title': 'Construction Management',
                'description': (
                    'Professional management applied to planning, design and construction — '
                    'controlling schedule, scope, cost and quality throughout.'
                ),
                'display_order': 3,
            },
            {
                'number': '04',
                'title': 'General Contracting',
                'description': (
                    'Single-point accountability on site. One team answerable for programme, '
                    'workmanship, safety and the final handover.'
                ),
                'display_order': 4,
            },
        ]
        for item in services_data:
            obj, created = Service.objects.update_or_create(
                number=item['number'],
                defaults={
                    'title': item['title'],
                    'description': item['description'],
                    'display_order': item['display_order'],
                    'is_active': True,
                }
            )
            status_text = 'Created' if created else 'Updated'
            self.stdout.write(f"  [Service] {status_text}: {obj.number} - {obj.title}")

        # 2. Company Stats
        stats_data = [
            {'value': '20+', 'label': 'Years on site', 'display_order': 1},
            {'value': '150+', 'label': 'Projects delivered', 'display_order': 2},
            {'value': '5', 'label': 'Sectors served', 'display_order': 3},
            {'value': '100%', 'label': 'Repeat-client intent', 'display_order': 4},
        ]
        for item in stats_data:
            obj, created = CompanyStat.objects.update_or_create(
                label=item['label'],
                defaults={
                    'value': item['value'],
                    'display_order': item['display_order'],
                    'is_active': True,
                }
            )
            status_text = 'Created' if created else 'Updated'
            self.stdout.write(f"  [Stat] {status_text}: {obj.value} {obj.label}")

        # 3. Process Steps
        process_data = [
            {
                'number': '01',
                'title': 'Consultation',
                'description': (
                    'We start with a deep-dive on your vision, functional programme, target '
                    'date and budget envelope. Senior engineers, not sales staff.'
                ),
                'display_order': 1,
            },
            {
                'number': '02',
                'title': 'Site Assessment',
                'description': (
                    'Geotechnical, topographic and regulatory feasibility to surface risks '
                    'early — before contracts, not after.'
                ),
                'display_order': 2,
            },
            {
                'number': '03',
                'title': 'Planning',
                'description': (
                    'Master programme, work breakdown structure and resource loading. '
                    'Every project runs on a live schedule from day one.'
                ),
                'display_order': 3,
            },
            {
                'number': '04',
                'title': 'Design Coordination',
                'description': (
                    'Architect, structural and MEP alignment with clash resolution using BIM. '
                    'Fewer surprises, faster execution.'
                ),
                'display_order': 4,
            },
            {
                'number': '05',
                'title': 'Budget Estimation',
                'description': (
                    'Detailed Bill of Quantities, value-engineered options and a locked '
                    'Guaranteed Maximum Price after design freeze.'
                ),
                'display_order': 5,
            },
            {
                'number': '06',
                'title': 'Construction',
                'description': (
                    'Civil, structural, MEP and finishing under one programme. Weekly MPRs, '
                    'live dashboards, transparent progress.'
                ),
                'display_order': 6,
            },
            {
                'number': '07',
                'title': 'Quality Inspection',
                'description': (
                    'Stage-wise QA/QC with third-party material testing, snag and de-snag '
                    'closure before handover.'
                ),
                'display_order': 7,
            },
            {
                'number': '08',
                'title': 'Handover',
                'description': (
                    'Commissioning, documentation, warranties and keys handover. You get an '
                    'operating facility, not a punch list.'
                ),
                'display_order': 8,
            },
            {
                'number': '09',
                'title': 'Maintenance',
                'description': (
                    'Defect-liability support and annual maintenance contracts covering '
                    'civil, MEP and finishing systems.'
                ),
                'display_order': 9,
            },
        ]
        for item in process_data:
            obj, created = ProcessStep.objects.update_or_create(
                number=item['number'],
                defaults={
                    'title': item['title'],
                    'description': item['description'],
                    'display_order': item['display_order'],
                    'is_active': True,
                }
            )
            status_text = 'Created' if created else 'Updated'
            self.stdout.write(f"  [Process] {status_text}: {obj.number} - {obj.title}")

        # 4. Testimonials
        testimonials_data = [
            {
                'quote': (
                    'We gave Charul the contracting of our office construction. '
                    'On-time delivery, with no compromise on quality.'
                ),
                'client_name': '',
                'company': '',
                'display_order': 1,
            },
            {
                'quote': (
                    'A tagline they actually live up to, and a team that works hard. '
                    'Trustworthy for any project consultancy.'
                ),
                'client_name': '',
                'company': '',
                'display_order': 2,
            },
        ]
        for item in testimonials_data:
            obj, created = Testimonial.objects.update_or_create(
                quote=item['quote'],
                defaults={
                    'client_name': item['client_name'],
                    'company': item['company'],
                    'display_order': item['display_order'],
                    'is_active': True,
                }
            )
            status_text = 'Created' if created else 'Updated'
            self.stdout.write(f"  [Testimonial] {status_text}: {obj}")

        # 5. Projects
        projects_data = [
            {
                'title': 'Dr. Shah Hospital',
                'slug': 'dr-shah-hospital',
                'category': 'Commercial',
                'location': 'Yeola',
                'year': 2019,
                'scope': 'Turnkey · Construction management',
                'short_description': 'A working hospital built around clinical flow.',
                'description': (
                    'A working hospital built around clinical flow — services routed, '
                    'finishes specified for hygiene, handed over ward by ward without stopping care.'
                ),
                'is_featured': True,
                'display_order': 1,
            },
            {
                'title': 'Lava Cast Works',
                'slug': 'lava-cast-works',
                'category': 'Industrial',
                'location': 'Sinnar MIDC',
                'year': 2021,
                'scope': 'General contracting',
                'short_description': 'Steel-framed foundry shed with heavy crane loads.',
                'description': (
                    "Steel-framed foundry shed with heavy crane loads, deep foundations and a "
                    "programme tied to the client's machinery delivery dates."
                ),
                'is_featured': True,
                'display_order': 2,
            },
            {
                'title': 'Sai Residency',
                'slug': 'sai-residency',
                'category': 'Residential',
                'location': 'Nashik',
                'year': 2018,
                'scope': 'Project management',
                'short_description': 'Apartments planned for cross ventilation and daylight.',
                'description': (
                    'Apartments planned for cross ventilation and daylight, delivered on a '
                    'fixed programme with finishes chosen for a twenty-year life.'
                ),
                'is_featured': True,
                'display_order': 3,
            },
            {
                'title': 'York Winery',
                'slug': 'york-winery',
                'category': 'Farm House',
                'location': 'Gangapur Road',
                'year': 2016,
                'scope': 'Turnkey · Landscape',
                'short_description': 'Hospitality and production under one roof.',
                'description': (
                    'Hospitality and production under one roof, set into the slope so the '
                    'vineyard stays the view from every terrace.'
                ),
                'is_featured': True,
                'display_order': 4,
            },
            {
                'title': 'Patilwadi Estate',
                'slug': 'patilwadi-estate',
                'category': 'Landscape',
                'location': 'Trimbak Road',
                'year': 2023,
                'scope': 'Landscape · Contracting',
                'short_description': 'Grading, water storage, stone walls and planting.',
                'description': (
                    'Grading, water storage, stone walls and planting shaped into a '
                    'working farm that reads as a garden.'
                ),
                'is_featured': True,
                'display_order': 5,
            },
        ]
        for item in projects_data:
            obj, created = Project.objects.update_or_create(
                slug=item['slug'],
                defaults={
                    'title': item['title'],
                    'category': item['category'],
                    'location': item['location'],
                    'year': item['year'],
                    'scope': item['scope'],
                    'short_description': item['short_description'],
                    'description': item['description'],
                    'is_featured': item['is_featured'],
                    'display_order': item['display_order'],
                    'is_active': True,
                }
            )
            status_text = 'Created' if created else 'Updated'
            self.stdout.write(f"  [Project] {status_text}: {obj.title} ({obj.year})")

        self.stdout.write(self.style.SUCCESS('Successfully seeded all website data!'))
