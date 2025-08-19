from . import translations
from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import ContactInfo

admin.site.register(ContactInfo,TranslationAdmin)