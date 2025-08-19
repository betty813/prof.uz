from modeltranslation.translator import register, TranslationOptions
from .models import Assessment, Dimension, Question, AnswerOption

@register(Assessment)
class AssessmentTranslationOptions(TranslationOptions):
    fields = ("title", "description",)

@register(Dimension)
class DimensionTranslationOptions(TranslationOptions):
    fields = ("name", "description",)

@register(Question)
class QuestionTranslationOptions(TranslationOptions):
    fields = ("text",)

@register(AnswerOption)
class AnswerOptionTranslationOptions(TranslationOptions):
    fields = ("text",)
