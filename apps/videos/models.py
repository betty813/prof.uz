from django.db import models
from apps.core.models import BaseModel
from apps.professions.models import Profession

class VideoLesson(BaseModel):
    title = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    video_url = models.URLField(blank=True)   
    video_file = models.FileField(upload_to="videos/files/", blank=True, null=True)
    thumbnail = models.ImageField(upload_to="videos/thumbnails/", blank=True, null=True)
    duration_seconds = models.PositiveIntegerField(default=0)
    profession = models.ForeignKey(Profession, on_delete=models.SET_NULL, null=True, blank=True, related_name="videos")
    is_published = models.BooleanField(default=True)

    def __str__(self):
        return self.title
