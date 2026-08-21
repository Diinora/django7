from django.db import models
class Kategoriya(models.Model):
    ati=models.CharField(max_length=150)
    magliwmat=models.TextField(blank=True)
    onim_id=models.TextField(blank=True)
    aktiv=models.BooleanField(default=True)
    ikonka=models.CharField(max_length=50,blank=True)

class Onim(models.Model):
    ati=models.CharField(max_length=100)
    kategoriya=models.ForeignKey(Kategoriya,on_delete=models.CASCADE)
    mugdar=models.IntegerField()
    summa=models.DecimalField(max_digits=10,decimal_places=2)
    mamleket=models.CharField(max_length=100,blank=True)

class Qariydar(models.Model):
    ati=models.CharField(max_length=100)
    telefon=models.CharField(max_length=25)
    email=models.EmailField(blank=True)
    manzil=models.CharField(max_length=100)
    doimiy_qariydar=models.BooleanField(default=True)

class Haywan(models.Model):
    ati=models.CharField(max_length=100)
    summa=models.DecimalField(max_digits=10,decimal_places=2)
    jasi=models.IntegerField(null=True,blank=True)
    emlengen=models.BooleanField(default=True)
    nasli=models.CharField(max_length=100,blank=True)

class Buyrtpa(models.Model):
    mijoz=models.ForeignKey(Qariydar,on_delete=models.CASCADE)
    onim=models.ForeignKey(Onim, on_delete=models.CASCADE)
    sane= models.DateTimeField(auto_now_add=True)
    mugdar=models.IntegerField(default=1)
    summa= models.DecimalField(max_digits=10, decimal_places=2)

