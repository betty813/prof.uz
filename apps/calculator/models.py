
from django.db import models
from apps.core.models import BaseModel
from apps.professions.models import Profession

class Subject(BaseModel):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class ProfessionSubjectWeight(BaseModel):
    profession = models.ForeignKey(Profession, on_delete=models.CASCADE, related_name="subject_weights")
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name="profession_weights")
    weight = models.PositiveIntegerField()  
    class Meta:
        unique_together = ("profession", "subject")
