from django.db import models

# Create your models here.

class Kategoriya(models.Model):
    nomi= models.CharField(max_length=100)
    
    def __str__(self):
        return self.nomi
    

class Mahsulot(models.Model):
    kategoriya = models.ForeignKey(Kategoriya, on_delete=models.CASCADE)
    model = models.CharField(max_length=200)
    narx = models.DecimalField(max_digits=10, decimal_places=2)
    rasm = models.ImageField(upload_to='texnikalar/')
    mavjud = models.BooleanField(default=True)
    malumot = models.TextField() 
    
    def __str__(self):
        return self.model
    
    