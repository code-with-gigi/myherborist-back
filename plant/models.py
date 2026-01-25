from django.db import models

from therapeutic_property.models import TherapeuticProperty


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
    therapeutic_properties = models.ManyToManyField(
        TherapeuticProperty,
        through="PlantTherapeuticProperty",
        related_name="plants",
    )

    def __str__(self) -> str:
        return f"{str(self.genus).capitalize()} {str(self.species).lower()} ({str(self.family).capitalize()})"


class PlantPart(models.TextChoices):
    AERIAL_PART = "Partie Aérienne", "Partie Aérienne"
    BARK = "Ecorce", "Ecorce"
    BURGEON = "Bourgeon", "Bourgeon"
    FEMALE_CONE = "Female cone", "Female cone"
    FEMALE_INFLORESCENCE = "Inflorescence femelle", "Inflorescence femelle"
    FLOWER = "Fleur", "Fleur"
    FLOWER_BRACT = "Fleur et bractée", "Fleur et bractée"
    FLOWER_LEAF = "Fleur et feuille", "Fleur et feuille"
    FLOWER_TOP = "Sommité fleurie", "Sommité fleurie"
    FRUIT = "Fruit", "Fruit"
    GERM = "Semence", "Semence"
    LEAF = "Feuille", "Feuille"
    PETAL = "Pétale", "Pétale"
    SAPWOOD = "Aubier", "Aubier"
    SILK = "Style", "Style"
    STERILE_STEM = "Tige stérile", "Tige stérile"
    RHIZOME = "Rhizome", "Rhizome"
    ROOT = "Racine", "Racine"
    SEED = "Graine", "Graine"
    STALK = "Pédoncule", "Pédoncule"
    WHOLE_PLANT = "Plante entière", "Plante entière"
    WHOLE_PLANT_FLOWER = "Plante entière fleurie", "Plante entière fleurie"


class PlantTherapeuticProperty(models.Model):
    plant = models.ForeignKey(Plant, on_delete=models.CASCADE)
    property = models.ForeignKey(TherapeuticProperty, on_delete=models.CASCADE)
    plant_part = models.CharField(max_length=50, choices=PlantPart.choices)

    def __str__(self) -> str:
        return f"{self.plant}: {self.plant_part} - {self.property}"
