from . import translations
from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import ResumeQuestion,ResumeTemplate,Resume

admin.site.register(ResumeTemplate,TranslationAdmin)
admin.site.register(ResumeQuestion,TranslationAdmin)
admin.site.register(Resume)