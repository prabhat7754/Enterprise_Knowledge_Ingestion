from django.db import models


class Document(models.Model):
    DOCUMENT_TYPES = [
        ("HR", "HR"),
        ("LEGAL", "Legal"),
        ("FINANCE", "Finance"),
        ("GENERAL", "General"),
    ]

    ACCESS_LEVELS = [
        ("PUBLIC", "Public"),
        ("PRIVATE", "Private"),
        ("CONFIDENTIAL", "Confidential"),
    ]

    title = models.CharField(max_length=200)

    uploaded_file = models.FileField(
        upload_to="documents/"
    )

    document_type = models.CharField(
        max_length=20,
        choices=DOCUMENT_TYPES,
        default="GENERAL"
    )

    access_level = models.CharField(
        max_length=20,
        choices=ACCESS_LEVELS,
        default="PUBLIC"
    )

    uploaded_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title