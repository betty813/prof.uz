from django.db import models
from apps.core.models import BaseModel

class ContactInfo(BaseModel):
    phone = models.CharField(max_length=50, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    map_embed_html = models.TextField(blank=True)

    def __str__(self):
        return self.email or self.phone or "Contact"
