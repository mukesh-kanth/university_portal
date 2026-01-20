from django.db import models

# Create your models here.

class University(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class ApplicationField(models.Model):
    FIELD_TYPES = (
        ('text', 'Text'),
        ('file', 'File'),
    )

    university = models.ForeignKey(
        University,
        related_name='fields',
        on_delete=models.CASCADE
    )
    label = models.CharField(max_length=255)
    field_type = models.CharField(max_length=10, choices=FIELD_TYPES)
    is_required = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.label} - {self.university.name}"


class ApplicationSubmission(models.Model):
    university = models.ForeignKey(
        University,
        on_delete=models.CASCADE
    )
    submitted_at = models.DateTimeField(auto_now_add=True)


class ApplicationResponse(models.Model):
    submission = models.ForeignKey(
        ApplicationSubmission,
        related_name='responses',
        on_delete=models.CASCADE
    )
    field = models.ForeignKey(ApplicationField, on_delete=models.CASCADE)
    value_text = models.TextField(blank=True, null=True)
    value_file = models.FileField(
        upload_to='uploads/',
        blank=True,
        null=True
    )
