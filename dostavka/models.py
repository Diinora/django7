from django.db import models
class Kategoriya(models.Model):
    ati=models.CharField(max_length=100)
    magliwmat=models.TextField(blank=True)
    ikonka=models.TextField(blank=True)
    sani=models.IntegerField(default=0)
    aktiv=models.BooleanField(default=True)

class Onim(models.Model):
    ati=models.CharField(max_length=100)
    kategoriya=models.ForeignKey(Kategoriya,on_delete=models.CASCADE)
    summa=models.IntegerField()
    organik=models.BooleanField(default=False)
    muddeti=models.DateField()

class Mijoz(models.Model):
    ati=models.CharField(max_length=100)
    telefon=models.CharField(max_length=20)
    manzil=models.CharField(max_length=100)
    email=models.EmailField(blank=True)
    registration=models.DateField(auto_now_add=True)

class Buyrtpa(models.Model):
    mijoz=models.ForeignKey(Mijoz,on_delete=models.CASCADE)
    sane=models.DateTimeField(auto_now_add=True)
    jagdayi=models.CharField(max_length=50,default="qabil etildi")
    tolew_turi=models.CharField(max_length=50,default="naq")
    jetkeriw_manzili=models.CharField(max_length=100)

class Jetkerip_beriwshi(models.Model):
    ati=models.CharField(max_length=100)
    telefon=models.CharField(max_length=25)
    mashina_nomeri=models.CharField(max_length=25)
    smena=models.CharField(max_length=50)
    qabil_etilgen=models.IntegerField(default=0)

