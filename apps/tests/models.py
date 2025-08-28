from django.db import models
from apps.core.models import BaseModel
from apps.professions.models import Profession
from django.contrib.auth.models import User
from django.conf import settings

class Assessment(BaseModel):
    slug = models.SlugField(max_length=180, unique=True)
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.title


class Dimension(BaseModel):
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Question(BaseModel):
    QUESTION_TYPES = (
        ("single", "Single choice"),
        ("multi", "Multiple choice"),
        ("scale", "Rating scale"),
        ("text", "Open text"),
        ("image_choice", "Image choice"),
    )

    assessment = models.ForeignKey(Assessment, on_delete=models.CASCADE, related_name="questions")
    text = models.TextField()
    question_type = models.CharField(max_length=30, choices=QUESTION_TYPES, default="single")
    image = models.ImageField(upload_to="tests/questions/", blank=True, null=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ("order",)

    def __str__(self):
        return self.text[:60]


class AnswerOption(BaseModel):
    question = models.ForeignKey(Question, on_delete=models.CASCADE, related_name="options")
    text = models.CharField(max_length=400, blank=True)  
    image = models.ImageField(upload_to="tests/options/", blank=True, null=True)
    order = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ("order",)

    def __str__(self):
        return self.text or f"Option #{self.order}"


class OptionScore(BaseModel):
    option = models.ForeignKey(AnswerOption, on_delete=models.CASCADE, related_name="scores")
    dimension = models.ForeignKey(Dimension, on_delete=models.CASCADE, related_name="option_scores")
    value = models.IntegerField()  

    class Meta:
        unique_together = ("option", "dimension")


class AssessmentResult(BaseModel):
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name="assessment_results")
    assessment = models.ForeignKey(Assessment, on_delete=models.PROTECT, related_name="results")
    dimension_scores = models.JSONField(default=dict)  
    answers = models.JSONField(default=dict) 
    recommendations = models.JSONField(default=list)  
    chart_data = models.JSONField(default=dict, blank=True)

    def __str__(self):
        return f"Result {self.pk} for {self.user or 'anon'}"
