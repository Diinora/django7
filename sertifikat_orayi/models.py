from django.db import models

class Sertifikat_turi(models.Model):
    name=models.CharField(max_length=150)
    summa=models.DecimalField(max_digits=10,decimal_places=2)
    dawamiyligi_jil=models.IntegerField(default=1)
    magliwmat=models.TextField(blank=True)
    dareje=models.CharField(max_length=50,blank=True)

class Student(models.Model):
    name=models.CharField(max_length=150)
    telefon=models.CharField(max_length=25)
    passport=models.CharField(max_length=20)
    email=models.EmailField(blank=True)
    birthday=models.DateField()

class Imtihan(models.Model):
    sertifikat_turi=models.ForeignKey(Sertifikat_turi,on_delete=models.CASCADE)
    sane=models.DateField()
    manzil=models.CharField(max_length=100)
    baslaniw_waqti=models.TimeField()
    dawamiyligi_minut=models.IntegerField(default=120)

class Registraciya(models.Model):
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    imtihan=models.ForeignKey(Imtihan,on_delete=models.CASCADE)
    regist_sane=models.DateTimeField(auto_now_add=True)
    tolengen=models.BooleanField(default=False)
    izoh=models.TextField(blank=True)

class Natiyje(models.Model):
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    ball=models.DecimalField(max_digits=5,decimal_places=2)
    jagdayi=models.CharField(max_length=100)
    sertifikat_nomer=models.CharField(max_length=100,blank=True)
    berilgen_sane=models.DateField(null=True,blank=True)
    