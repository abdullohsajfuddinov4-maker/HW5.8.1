from django.db import models

# Create your models here.
class Soha(models.Model):
    name = models.CharField(max_length=101)
    prof = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.name},{self.prof}'

class Shahar(models.Model):
    shahaar_name = models.CharField(max_length=120)
    filial = models.CharField(max_length=100)

    def __str__(self):
        return f'{self.shahaar_name},{self.filial}'

class Markaz(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='markaz/', blank=True, null=True)

    def __str__(self):
        return self.name

class Sinif(models.Model):
    markaz = models.ForeignKey(Markaz,on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    soha = models.ForeignKey(Soha,on_delete=models.CASCADE)
    ustoz = models.CharField(max_length=100)
    shahar = models.ForeignKey(Shahar,on_delete= models.CASCADE)
    vaqt = models.TimeField(blank=True,null=True)
    price = models.DecimalField(max_digits=12,decimal_places=2)
    create_at = models.DateField(auto_now_add=True)


    def __str__(self):
        return self.name
