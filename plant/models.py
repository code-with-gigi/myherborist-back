from django.db import models


class Family(models.TextChoices):
    APIACEAE = "Apiaceae", "Apiaceae"
    ASTERACEAE = "Asteraceae", "Asteraceae"
    BETULACEAE = "Betulaceae", "Betulaceae"
    BORAGINACEAE = "Boraginaceae", "Boraginaceae"
    BRASSICACEAE = "Brassicaceae", "Brassicaceae"
    CANNABACEAE = "Cannabaceae", "Cannabaceae"
    CAPRIFOLIACEAE = "Caprifoliaceae", "Caprifoliaceae"
    CORYLACEAE = "Corylaceae", "Corylaceae"
    CUPRESSACEAE = "Cupressaceae", "Cupressaceae"
    EQUISETACEAE = "Equisetaceae", "Equisetaceae"
    ERICACEAE = "Ericaceae", "Ericaceae"
    FABACEAE = "Fabaceae", "Fabaceae"
    GENTIANACEAE = "Gentianaceae", "Gentianaceae"
    GINKGOACEAE = "Ginkgoaceae", "Ginkgoaceae"
    GROSSULARIACEAE = "Grossulariaceae", "Grossulariaceae"
    HIPERICACEAE = "Hipericaceae", "Hipericaceae"
    HIPPOCASTANACEAE = "Hippocastanaceae", "Hippocastanaceae"
    LAMIACEAE = "Lamiaceae", "Lamiaceae"
    LAURACEAE = "Lauraceae", "Lauraceae"
    LILIACEAE = "Liliaceae", "Liliaceae"
    LINACEAE = "Linaceae", "Linaceae"
    MAGNOLIACEAE = "Magnoliaceae", "Magnoliaceae"
    MALVACEAE = "Malvaceae", "Malvaceae"
    MENYANTHACEAE = "Menyanthaceae", "Menyanthaceae"
    MYRTACEAE = "Myrtaceae", "Myrtaceae"
    OLEACEAE = "Oleaceae", "Oleaceae"
    PAPAVERACEAE = "Papaveraceae", "Papaveraceae"
    PASSIFLORACEAE = "Passifloraceae", "Passifloraceae"
    PINACEAE = "Pinaceae", "Pinaceae"
    PLANTAGINACEAE = "Plantaginaceae", "Plantaginaceae"
    POACEAE = "Poaceae", "Poaceae"
    RHAMNACEAE = "Rhamnaceae", "Rhamnaceae"
    ROSACEAE = "Rosaceae", "Rosaceae"
    RUBIACEAE = "Rubiaceae", "Rubiaceae"
    RUTACEAE = "Rutaceae", "Rutaceae"
    SALICACEAE = "Salicaceae", "Salicaceae"
    SCROPHULARIACEAE = "Scrophulariaceae", "Scrophulariaceae"
    SOLANACEAE = "Solanaceae", "Solanaceae"
    TILIACEAE = "Tiliaceae", "Tiliaceae"
    URTICACEAE = "Urticaceae", "Urticaceae"
    VERBENACEAE = "Verbenaceae", "Verbenaceae"
    VIOLACEAE = "Violaceae", "Violaceae"
    VITACEAE = "Vitaceae", "Vitaceae"


class Plant(models.Model):
    """Describe a plant.
    If not explicitly say differently fields are to be set in latin
    """

    vernacular_name = models.CharField(help_text="defaultly set in french")
    family = models.CharField(max_length=50, choices=Family.choices)
    genus = models.CharField(help_text="In latin")
    species = models.CharField(help_text="In latin")
    is_pharma_free = models.BooleanField(default=False)

    def __str__(self) -> str:
        return f"{self.genus.capitalize()} {self.species.lower()} ({self.family.capitalize()})"
