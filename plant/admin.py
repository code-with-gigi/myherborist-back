from django.contrib import admin

from plant.models import Plant, PlantTherapeuticProperty


class PlantTherapeuticPropertyInline(admin.TabularInline):
    model = PlantTherapeuticProperty
    extra = 1
    autocomplete_fields = ["property"]
    fields = ("property", "plant_part")


@admin.register(Plant)
class PlantAdmin(admin.ModelAdmin):
    inlines = [PlantTherapeuticPropertyInline]


@admin.register(PlantTherapeuticProperty)
class PlantTherapeuticPropertyAdmin(admin.ModelAdmin):
    list_display = ("plant", "property", "plant_part")
    list_filter = ("plant_part",)
    search_fields = (
        "plant__name",
        "property__name",
    )
