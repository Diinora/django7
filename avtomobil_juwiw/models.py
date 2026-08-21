from django.db import models
class Xizmet_turi(models.Model):
    ati=models.CharField(max_length=100)
    summa=models.DecimalField(max_digits=10,decimal_places=2)
    dawamiyligi_minut=models.IntegerField(default=30)
    magliwmat=models.TextField(blank=True)
    mashina_turi=models.CharField(max_length=100,default="Barliq turdegi")

class Mijoz(models.Model):
    name=models.CharField(max_length=150)
    telefon=models.CharField(max_length=25)
    email=models.EmailField(blank=True)
    turaqli=models.BooleanField(default=True)
    skidka=models.CharField(max_length=30,blank=True)

class Avtomobil(models.Model):
    mijoz=models.ForeignKey(Mijoz,on_delete=models.CASCADE)
    marka=models.CharField(max_length=50)
    nomer=models.CharField(max_length=20)
    ren=models.CharField(max_length=50)
    jil=models.IntegerField()

class Nawbet(models.Model):
    avtomobil=models.ForeignKey(Avtomobil,on_delete=models.CASCADE)
    xizmet=models.ForeignKey(Xizmet_turi, on_delete=models.CASCADE)
    sane=models.DateTimeField(auto_now_add=True)
    tolengen=models.BooleanField(default=False)
    jagdayi=models.CharField(max_length=30,default="Kutilmekte")

class Jumisshi(models.Model):
    name=models.CharField(max_length=100)
    lawazimi=models.CharField(max_length=100)
    telefon=models.CharField(max_length=25)
    smena=models.CharField(max_length=30)
    staj=models.IntegerField(default=0)


