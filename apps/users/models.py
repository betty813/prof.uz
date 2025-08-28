from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
from apps.core.models import BaseModel  


class Profile(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")

    REGION_CHOICES = (
        ("Andijan", _("Andijan")),
        ("Farg'ona", _("Farg'ona")),
        ("Namangan", _("Namangan")),
        ("Toshkent", _("Toshkent")),
        ("Samarqand", _("Samarqand")),
        ("Qashqadaryo", _("Qashqadaryo")),
        ("Surxondaryo", _("Surxondaryo")),
        ("Sirdaryo", _("Sirdaryo")),
        ("Xorazm", _("Xorazm")),
        ("Buxoro", _("Buxoro")),
        ("Navoiy", _("Navoiy")),
        ("Jizzax", _("Jizzax")),
    )

    GRADE_CHOICES = (
        ("1", "1-sinf"),
        ("2", "2-sinf"),
        ("3", "3-sinf"),
        ("4", "4-sinf"),
        ("5", "5-sinf"),
        ("6", "6-sinf"),
        ("7", "7-sinf"),
        ("8", "8-sinf"),
        ("9", "9-sinf"),
        ("10", "10-sinf"),
        ("11", "11-sinf"),
    )

    region = models.CharField(max_length=50, choices=REGION_CHOICES,blank=True,null=True)
    district = models.CharField(max_length=100,blank=True,null=True)   
    school = models.CharField(max_length=100,blank=True,null=True)     
    grade = models.CharField(max_length=2, choices=GRADE_CHOICES,blank=True,null=True)  
    class_group = models.CharField(max_length=10, blank=True, null=True)  

    bio = models.TextField(_("Bio"), blank=True, null=True)
    avatar = models.ImageField(_("Avatar"), upload_to="avatars/", blank=True, null=True)
    education = models.CharField(_("Education"), max_length=255, blank=True, null=True)
    profession = models.CharField(_("Profession"), max_length=255, blank=True, null=True)
    experience = models.PositiveIntegerField(_("Years of Experience"), blank=True, null=True)
    master_status = models.BooleanField(_("Master"), default=False)

    def __str__(self):
        return self.user.username
