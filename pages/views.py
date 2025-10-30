from django.shortcuts import render, get_object_or_404
from .models import Program, Kategori

# Ana sayfa view
def index(request):
    kategoriler = Kategori.objects.all()
    return render(request, 'index.html', {'kategoriler': kategoriler})

# Tüm programlar
def tum_programlar(request):
    programlar = Program.objects.all()
    return render(request, 'tum_programlar.html', {'programlar': programlar})

# Program detay sayfası
def program_detay(request, program_id):
    program = get_object_or_404(Program, id=program_id)
    return render(request, 'program_detay.html', {'program': program})

# Kategoriler listesi
def kategoriler(request):
    kategoriler = Kategori.objects.all()
    return render(request, 'kategoriler.html', {'kategoriler': kategoriler})

# Kategoriye tıklandığında altındaki programlar
def kategori_detay(request, kategori_id):
    kategori = get_object_or_404(Kategori, id=kategori_id)
    programlar = Program.objects.filter(kategori=kategori)
    return render(request, 'kategori_detay.html', {'kategori': kategori, 'programlar': programlar})
