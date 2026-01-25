from django.contrib import admin

from therapeutic_property.models import TherapeuticProperty


@admin.register(TherapeuticProperty)
class TherapeuticPropertyAdmin(admin.ModelAdmin):
    search_fields = ("name",)
