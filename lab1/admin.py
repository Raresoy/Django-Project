from django.contrib import admin
from .models import Editura
from .models import Categorie
from .models import Autor
from .models import Carte
from .models import Oferta
from .models import Utilizator
from .models import Comanda
from .models import Review
from .models import Rating
from .models import Vizualizare
from .models import TrimitereMail


class CarteAdmin(admin.ModelAdmin):
    list_display = ('titlu', 'pret', 'stoc', 'id_editura', 'id_categorie', 'data_adaugarii')
    search_fields = ('titlu', 'stoc')
    ordering = ['titlu']
    list_filter = ('stoc', 'id_editura')
    list_per_page = 5

class EdituraAdmin(admin.ModelAdmin):
    list_display = ('nume', 'oras', 'tara')
    search_fields = ('nume', 'tara')
    list_per_page = 5

class CategorieAdmin(admin.ModelAdmin):
    list_display = ('nume', 'descriere')
    search_fields = ('nume', 'descriere')
    list_per_page = 5

class AutorAdmin(admin.ModelAdmin):
    list_display = ('prenume', 'nume', 'nationalitate', 'data_nasterii')
    search_fields = ('nume', 'nationalitate')
    list_per_page = 5
    
    fieldsets = (
            ('Informatii Principale', {
                'fields': ('prenume', 'nume', 'nationalitate')
            }),
            ('Date Suplimentare', {
                'fields': ('data_nasterii',),
                'classes': ('collapse',),
            }),
    )

class OfertaAdmin(admin.ModelAdmin):
    list_display = ('reducere', 'data_incepere', 'data_incheiere', 'id_carte')
    search_fields = ('reducere', 'data_incepere')
    list_per_page = 5


admin.site.register(Carte, CarteAdmin)
admin.site.register(Editura, EdituraAdmin)
admin.site.register(Categorie, CategorieAdmin)
admin.site.register(Autor, AutorAdmin)
admin.site.register(Oferta, OfertaAdmin)
admin.site.register(Utilizator)
admin.site.register(Comanda)
admin.site.register(Rating)
admin.site.register(Review)
admin.site.register(Vizualizare)
admin.site.register(TrimitereMail)

admin.site.site_title = "Admin Site"
admin.site.site_header = "Panou de Administrare Site"