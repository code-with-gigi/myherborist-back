from django.db import models


class TherapeuticProperty(models.Model):
    name = models.CharField(help_text="Defaultly in french")
    description = models.CharField(help_text="Defaultly in french")

    def __str__(self) -> str:
        return str(self.name)
