from django.contrib import admin

# Register your models here.

from .models import (
    University,
    ApplicationField,
    ApplicationSubmission,
    ApplicationResponse
)

admin.site.register(University)
admin.site.register(ApplicationField)
admin.site.register(ApplicationSubmission)
admin.site.register(ApplicationResponse)
