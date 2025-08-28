from django.db import models
from apps.core.models import BaseModel

class Industry(BaseModel):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Skill(BaseModel):
    name = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Specialization(BaseModel):
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Profession(BaseModel):
    title = models.CharField(max_length=255)
    short_description = models.CharField(max_length=500, blank=True)
    long_description = models.TextField(blank=True)
    industry = models.ForeignKey(Industry, on_delete=models.SET_NULL, null=True, blank=True, related_name="professions")
    specialization = models.ForeignKey(Specialization, on_delete=models.SET_NULL, null=True, blank=True, related_name="professions")
    skills = models.ManyToManyField(Skill, blank=True, related_name="professions")
    is_featured = models.BooleanField(default=False)
    is_active = models.BooleanField(default=True)
    slug = models.SlugField(max_length=255, unique=True, blank=True)

    def __str__(self):
        return self.title


class ProfessionImage(BaseModel):
    profession = models.ForeignKey(Profession, on_delete=models.CASCADE, related_name="images")
    image = models.ImageField(upload_to="professions/images/")
    caption = models.CharField(max_length=255, blank=True)

    def __str__(self):
        return f"Image for {self.profession.title}"


class ProfessionPro(BaseModel):
    profession = models.ForeignKey(Profession, on_delete=models.CASCADE, related_name="pros")
    text = models.CharField(max_length=255)

    def __str__(self):
        return self.text


class ProfessionCon(BaseModel):
    profession = models.ForeignKey(Profession, on_delete=models.CASCADE, related_name="cons")
    text = models.CharField(max_length=255)

    def __str__(self):
        return self.text


class Workplace(BaseModel):
    name = models.CharField(max_length=255)
    description = models.TextField(blank=True)
    logo = models.ImageField(upload_to="workplaces/logos/", blank=True, null=True)

    def __str__(self):
        return self.name


class Salary(BaseModel):
    LEVEL_CHOICES = (
        ("junior", "Junior"),
        ("mid", "Middle"),
        ("senior", "Senior"),
        ("lead", "Lead"),
    )

    profession = models.ForeignKey(Profession, on_delete=models.CASCADE, related_name="salaries")
    level = models.CharField(max_length=20, choices=LEVEL_CHOICES)
    min_salary = models.DecimalField(max_digits=12, decimal_places=2)
    max_salary = models.DecimalField(max_digits=12, decimal_places=2)
    currency = models.CharField(max_length=10, default="UZS") 
    location = models.CharField(max_length=100, blank=True)

    class Meta:
        unique_together = ("profession", "level", "location")

    def __str__(self):
        return f"{self.profession.title} - {self.level}"


class Person(BaseModel):
    profession = models.ForeignKey(Profession, on_delete=models.CASCADE, related_name="people")
    name = models.CharField(max_length=255)
    headline = models.CharField(max_length=255, blank=True)
    bio = models.TextField(blank=True)
    photo = models.ImageField(upload_to="professionals/photos/", blank=True, null=True)
    is_featured = models.BooleanField(default=False)

    def __str__(self):
        return self.name
