from . import translations
from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import VideoLesson
admin.site.register(VideoLesson,TranslationAdmin)
