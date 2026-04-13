from django.db import migrations, models

class Recluta(models.Model):
    RANGOS = [
        ('Piloto', 'Piloto de X-Wing'),
        ('Jedi', 'Caballero Jedi'),
        ('Mecanico', 'Ingeniero de Droides'),
    ]
    nombre = models.CharField(max_length=100)
    planeta = models.CharField(max_length=100)
    rango = models.CharField(max_length=50, choices=RANGOS)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre