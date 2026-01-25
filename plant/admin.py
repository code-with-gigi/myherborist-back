from django.contrib import admin

from plant.models import Plant


@admin.register(Plant)
class PlantAdmin(admin.ModelAdmin):
    pass
