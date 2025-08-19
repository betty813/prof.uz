from modeltranslation.translator import register, TranslationOptions
from .models import VideoLesson

@register(VideoLesson)
class VideoLessonTranslationOptions(TranslationOptions):
    fields = ("title", "description",)
