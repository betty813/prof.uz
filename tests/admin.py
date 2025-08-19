from . import translations
from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import Assessment, Dimension, Question, AnswerOption
admin.site.register(Assessment,TranslationAdmin)
admin.site.register(Dimension,TranslationAdmin)
admin.site.register(Question,TranslationAdmin)
admin.site.register(AnswerOption,TranslationAdmin)

