from django.contrib import admin
from .models import Program, Kategori

@admin.register(Program)
class ProgramAdmin(admin.ModelAdmin):
    list_display = ('ad', 'kategori', 'aciklama', 'dosya_key', 'indirme_linki')
    list_filter = ('kategori',)
    search_fields = ('ad', 'aciklama', 'dosya_key')

admin.site.register(Kategori)
