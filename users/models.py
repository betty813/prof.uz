from django.db import models
from django.contrib.auth.models import User
from django.utils.translation import gettext_lazy as _
from core.models import BaseModel  

class Profile(BaseModel):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    bio = models.TextField(_("Bio"), blank=True, null=True)
    avatar = models.ImageField(_("Avatar"), upload_to="avatars/", blank=True, null=True)
    education = models.CharField(_("Education"), max_length=255, blank=True, null=True)
    profession = models.CharField(_("Profession"), max_length=255, blank=True, null=True)
    experience = models.PositiveIntegerField(_("Years of Experience"), blank=True, null=True)
    district = models.CharField(_("District"), max_length=255, blank=True, null=True)
    master_status = models.BooleanField(_("Master"), default=False)

    def __str__(self):
        return self.user.username
