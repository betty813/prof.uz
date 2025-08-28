from . import translations
from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import Profile
admin.site.register(Profile,TranslationAdmin)
