from . import translations
from django.contrib import admin
from modeltranslation.admin import TranslationAdmin
from .models import (
    Industry,
    Skill,
    Specialization,
    Profession,
    ProfessionImage,
    ProfessionPro,
    ProfessionCon,
    Workplace,
    Salary,
    Person
)

admin.site.register(Profession, TranslationAdmin)
admin.site.register(Industry,TranslationAdmin)
admin.site.register(Skill,TranslationAdmin)
admin.site.register(Specialization,TranslationAdmin)
admin.site.register(ProfessionImage,TranslationAdmin)
admin.site.register(ProfessionPro,TranslationAdmin)
admin.site.register(ProfessionCon,TranslationAdmin)
admin.site.register(Workplace,TranslationAdmin)
admin.site.register(Salary)
admin.site.register(Person,TranslationAdmin)
