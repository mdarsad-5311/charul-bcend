from django.db import models
from django.utils.text import slugify


class Service(models.Model):
    number = models.CharField(
        max_length=10,
        help_text="Display identifier, e.g. '01'"
    )
    title = models.CharField(max_length=200)
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['display_order', 'id']
        verbose_name = 'Service'
        verbose_name_plural = 'Services'

    def __str__(self):
        return f"{self.number} - {self.title}"


class Project(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(max_length=200, unique=True, blank=True)
    category = models.CharField(
        max_length=100,
        help_text="e.g. Commercial, Industrial, Residential, Farm House, Landscape"
    )
    short_description = models.CharField(max_length=300, blank=True)
    description = models.TextField(blank=True)
    location = models.CharField(
        max_length=150,
        help_text="e.g. Yeola, Sinnar MIDC, Nashik, Gangapur Road, Trimbak Road"
    )
    year = models.PositiveIntegerField(help_text="e.g. 2019")
    scope = models.CharField(
        max_length=250,
        help_text="e.g. Turnkey · Construction management"
    )
    client = models.CharField(max_length=200, blank=True)
    image = models.ImageField(upload_to='projects/', blank=True, null=True)
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['display_order', 'id']
        verbose_name = 'Project'
        verbose_name_plural = 'Projects'

    def __str__(self):
        return f"{self.title} ({self.year}) - {self.category}"

    def save(self, *args, **kwargs):
        if not self.slug:
            base_slug = slugify(self.title) or 'project'
            slug = base_slug
            counter = 1
            while Project.objects.filter(slug=slug).exclude(pk=self.pk).exists():
                slug = f"{base_slug}-{counter}"
                counter += 1
            self.slug = slug
        super().save(*args, **kwargs)


class ProcessStep(models.Model):
    number = models.CharField(
        max_length=10,
        help_text="Display identifier, e.g. '01'"
    )
    title = models.CharField(max_length=150)
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['display_order', 'id']
        verbose_name = 'Process Step'
        verbose_name_plural = 'Process Steps'

    def __str__(self):
        return f"{self.number} - {self.title}"


class Testimonial(models.Model):
    quote = models.TextField()
    client_name = models.CharField(max_length=150, blank=True)
    company = models.CharField(max_length=150, blank=True)
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['display_order', 'id']
        verbose_name = 'Testimonial'
        verbose_name_plural = 'Testimonials'

    def __str__(self):
        snippet = self.quote[:50] + "..." if len(self.quote) > 50 else self.quote
        return f"\"{snippet}\""


class CompanyStat(models.Model):
    value = models.CharField(
        max_length=50,
        help_text="e.g. '20+', '150+', '5', '100%'"
    )
    label = models.CharField(
        max_length=150,
        help_text="e.g. 'Years on site', 'Projects delivered'"
    )
    is_active = models.BooleanField(default=True)
    display_order = models.PositiveIntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['display_order', 'id']
        verbose_name = 'Company Statistic'
        verbose_name_plural = 'Company Statistics'

    def __str__(self):
        return f"{self.value} - {self.label}"


class ContactInquiry(models.Model):
    class Status(models.TextChoices):
        NEW = 'NEW', 'New'
        CONTACTED = 'CONTACTED', 'Contacted'
        CLOSED = 'CLOSED', 'Closed'

    name = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    company = models.CharField(max_length=150, blank=True)
    message = models.TextField()
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.NEW
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = 'Contact Inquiry'
        verbose_name_plural = 'Contact Inquiries'

    def __str__(self):
        return f"Inquiry from {self.name} ({self.email}) [{self.status}]"
