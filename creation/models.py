from django.db import models

# Create your models here.
class Employeur(models.Model):
    nom = models.CharField(max_length=150)
    prenom = models.CharField(max_length=100)
    numero = models.IntegerField()
    im = models.IntegerField()
    email = models.EmailField()
    date = models.DateField()
    

    class Meta:
        verbose_name = ('Employeur')
        verbose_name_plural = ('Employeurs')

    def __str__(self):
        return self.nom
