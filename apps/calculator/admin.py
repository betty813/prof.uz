from . import translations
from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import Subject, ProfessionSubjectWeight

admin.site.register(Subject, TranslationAdmin)
admin.site.register(ProfessionSubjectWeight)
