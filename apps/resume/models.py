from django.db import models
from apps.core.models import BaseModel
from django.contrib.auth.models import User
from django.conf import settings

class ResumeTemplate(BaseModel):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    preview = models.ImageField(upload_to="resume/templates/previews/", blank=True, null=True)
    template_file = models.FileField(upload_to="resume/templates/files/")

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class ResumeQuestion(BaseModel):
    section = models.CharField(max_length=100, blank=True)  
    question = models.CharField(max_length=500)
    field_name = models.CharField(max_length=150, blank=True)  
    def __str__(self):
        return self.question


class Resume(BaseModel):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="resumes")
    template = models.ForeignKey(ResumeTemplate, on_delete=models.SET_NULL, null=True, blank=True)
    data = models.JSONField(default=dict) 
    generated_pdf = models.FileField(upload_to="resumes/generated/", blank=True, null=True)
    is_public = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.user.username} - resume"
