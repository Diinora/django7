from django.db import models

class Mijoz(models.Model):
    name=models.CharField(max_length=150)
    telefon=models.CharField(max_length=25)
    email=models.EmailField(blank=True)
    manzil=models.CharField(max_length=150)
    turaqli_mijoz=models.BooleanField(default=False)

class Qurilma(models.Model):
    turi=models.CharField(max_length=150)
    model=models.CharField(max_length=150)
    mijoz=models.ForeignKey(Mijoz,on_delete=models.CASCADE)
    garantiya=models.BooleanField(default=False)
    seriya_nomer=models.CharField(max_length=100,blank=True)

class Usta(models.Model):
    name=models.CharField(max_length=150)
    qaniygeligi=models.CharField(max_length=100)
    telefon=models.CharField(max_length=30)
    staj=models.IntegerField()
    reyting=models.DecimalField(max_digits=3,decimal_places=1,default=5.0)

class Duzetiw(models.Model):
    qurilma=models.ForeignKey(Qurilma,on_delete=models.CASCADE)
    usta=models.ForeignKey(Usta,on_delete=models.CASCADE)
    problem=models.TextField()
    summa=models.IntegerField()
    jagdayi=models.CharField(max_length=100,default="Korip shigilmaqta")

class Diagnostika(models.Model):
    qurilma=models.ForeignKey(Qurilma,on_delete=models.CASCADE)
    natiyja = models.TextField()
    sane = models.DateTimeField(auto_now_add=True)
    diagnostika_summasi = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    maslahat = models.TextField(blank=True)