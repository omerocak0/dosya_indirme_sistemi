from django.db import models

class Kategori(models.Model):
    ad = models.CharField(max_length=100)

    def __str__(self):
        return self.ad

class Program(models.Model):
    ad = models.CharField(max_length=150)
    kategori = models.ForeignKey(Kategori, on_delete=models.CASCADE, related_name='programlar')
    aciklama = models.TextField(blank=True, null=True)
    indirme_linki = models.URLField(blank=True, null=True)
    dosya_key = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return self.ad
