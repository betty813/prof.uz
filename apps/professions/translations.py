from modeltranslation.translator import register, TranslationOptions
from .models import (
    Industry, Skill, Specialization, Profession, ProfessionImage,
    ProfessionPro, ProfessionCon, Workplace, Person
)

@register(Industry)
class IndustryTranslationOptions(TranslationOptions):
    fields = ("name",)

@register(Skill)
class SkillTranslationOptions(TranslationOptions):
    fields = ("name",)

@register(Specialization)
class SpecializationTranslationOptions(TranslationOptions):
    fields = ("name", "description",)

@register(Profession)
class ProfessionTranslationOptions(TranslationOptions):
    fields = ("title", "short_description", "long_description",)

@register(ProfessionImage)
class ProfessionImageTranslationOptions(TranslationOptions):
    fields = ("caption",)

@register(ProfessionPro)
class ProfessionProTranslationOptions(TranslationOptions):
    fields = ("text",)

@register(ProfessionCon)
class ProfessionConTranslationOptions(TranslationOptions):
    fields = ("text",)

@register(Workplace)
class WorkplaceTranslationOptions(TranslationOptions):
    fields = ("name", "description",)

@register(Person)
class PersonTranslationOptions(TranslationOptions):
    fields = ("name", "headline", "bio",)
