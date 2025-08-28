from modeltranslation.translator import register, TranslationOptions
from .models import ResumeTemplate, ResumeQuestion

@register(ResumeTemplate)
class ResumeTemplateTranslationOptions(TranslationOptions):
    fields = ("name", "description",)

@register(ResumeQuestion)
class ResumeQuestionTranslationOptions(TranslationOptions):
    fields = ("section", "question",)
