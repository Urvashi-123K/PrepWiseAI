from django.db import models

# from django.db import models


class Resume(models.Model):
    ROUND_CHOICES = [
        ('HR', 'HR'),
        ('TECHNICAL', 'Technical'),
        ('BOTH', 'Both'),
    ]

    title = models.CharField(max_length=200, blank=True, null=True)
    file = models.FileField(upload_to='resumes/')
    extracted_text = models.TextField(blank=True, null=True)
    round_type = models.CharField(max_length=20, choices=ROUND_CHOICES, default='BOTH')
    questions = models.TextField(blank=True, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title if self.title else f"Resume {self.id}"
