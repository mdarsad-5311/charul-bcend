from rest_framework import serializers
from .models import Service, Project, ProcessStep, Testimonial, CompanyStat, ContactInquiry


class ServiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Service
        fields = [
            'id',
            'number',
            'title',
            'description',
            'display_order',
            'created_at',
            'updated_at',
        ]


class ProjectSerializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = [
            'id',
            'title',
            'slug',
            'category',
            'short_description',
            'description',
            'location',
            'year',
            'scope',
            'client',
            'image',
            'is_featured',
            'display_order',
            'created_at',
            'updated_at',
        ]

    def get_image(self, obj):
        if not obj.image:
            return None
        request = self.context.get('request')
        if request is not None:
            return request.build_absolute_uri(obj.image.url)
        return obj.image.url


class ProcessStepSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProcessStep
        fields = [
            'id',
            'number',
            'title',
            'description',
            'display_order',
            'created_at',
            'updated_at',
        ]


class TestimonialSerializer(serializers.ModelSerializer):
    class Meta:
        model = Testimonial
        fields = [
            'id',
            'quote',
            'client_name',
            'company',
            'display_order',
            'created_at',
            'updated_at',
        ]


class CompanyStatSerializer(serializers.ModelSerializer):
    class Meta:
        model = CompanyStat
        fields = [
            'id',
            'value',
            'label',
            'display_order',
            'created_at',
            'updated_at',
        ]


class ContactInquirySerializer(serializers.ModelSerializer):
    class Meta:
        model = ContactInquiry
        fields = [
            'id',
            'name',
            'email',
            'phone',
            'company',
            'message',
            'status',
            'created_at',
        ]
        read_only_fields = ['id', 'status', 'created_at']

    def validate_name(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Name is required.")
        return value.strip()

    def validate_message(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError("Message is required.")
        return value.strip()
