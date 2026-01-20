from django.shortcuts import render

# Create your views here.
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import *
from .serializers import *
from .validations import validate_submission


class UniversityListAPI(APIView):
    def get(self, request):
        universities = University.objects.filter(is_active=True)
        serializer = UniversitySerializer(universities, many=True)
        return Response(serializer.data)


class ApplicationSubmitAPI(APIView):
    def post(self, request, university_id):
        university = University.objects.get(id=university_id)
        fields = university.fields.all()

        errors = validate_submission(fields, request.data, request.FILES)
        if errors:
            return Response(errors, status=400)

        submission = ApplicationSubmission.objects.create(
            university=university
        )

        for field in fields:
            if field.field_type == 'text':
                ApplicationResponse.objects.create(
                    submission=submission,
                    field=field,
                    value_text=request.data.get(str(field.id))
                )
            else:
                ApplicationResponse.objects.create(
                    submission=submission,
                    field=field,
                    value_file=request.FILES.get(str(field.id))
                )

        return Response(
            {"message": "Application submitted successfully"},
            status=201
        )
