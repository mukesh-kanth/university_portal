from rest_framework import serializers
from .models import *

class ApplicationFieldSerializer(serializers.ModelSerializer):
    class Meta:
        model = ApplicationField
        fields = ['id', 'label', 'field_type', 'is_required']


class UniversitySerializer(serializers.ModelSerializer):
    fields = ApplicationFieldSerializer(many=True)

    class Meta:
        model = University
        fields = ['id', 'name', 'description', 'fields']
