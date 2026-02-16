from django.db import models
import uuid
from django.utils import timezone
from django.contrib.auth.models import AbstractUser

NATIONALITATE_ALEGERI = [
    ('RO', 'Romana'),
    ('FR', 'Franceza'),
    ('EN', 'Engleza'),
    ('DE', 'Germana'),
    ('ES', 'Spaniola')
]

GEN_ALEGERI =[
    ('M', 'Masculin'),
    ('F', 'Feminin'),
    ('N', 'Nedefinit')
]

STATUS_COMANDA = [
    ('LI', 'Livrata'),
    ('AS', 'In asteptare'),
    ('AN', 'Anulata')
]

STATUS_STOC = [
    ('DISP', 'Disponibil'),
    ('LIMIT', 'Limitat'),
    ('EPUI', 'Epuizat')
]

ICON_ALEGERI = [
    ('fa-book', 'Carte'),
    ('fa-flask', 'Știință'),
    ('fa-heart', 'Dezvoltare Personală'),
    ('fa-rocket', 'Ficțiune Științifică'),
    ('fa-history', 'Istorie'),
    ('fa-paint-brush', 'Artă'),
    ('fa-code', 'Programare'),
    ('fa-utensils', 'Gătit'),
    ('fa-dumbbell', 'Sport'),
    ('fa-child', 'Copii'),
    ('fa-briefcase', 'Business'),
    ('fa-theater-masks', 'Teatru'),
    ('fa-music', 'Muzică'),
    ('fa-globe', 'Călătorii'),
    ('fa-brain', 'Psihologie'),
]

CULOARE_ALEGERI = [
    ('#3498db', 'Albastru'),
    ('#e74c3c', 'Roșu'),
    ('#2ecc71', 'Verde'),
    ('#f39c12', 'Portocaliu'),
    ('#9b59b6', 'Violet'),
    ('#1abc9c', 'Turcoaz'),
    ('#34495e', 'Gri Închis'),
    ('#e67e22', 'Portocaliu Închis'),
    ('#16a085', 'Verde Marin'),
    ('#c0392b', 'Roșu Închis'),
    ('#8e44ad', 'Violet Închis'),
    ('#27ae60', 'Verde Smarald'),
    ('#2980b9', 'Albastru Închis'),
    ('#f1c40f', 'Galben'),
    ('#d35400', 'Maro'),
]


class Editura(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    nume = models.CharField(max_length=100, unique=True)
    oras = models.CharField(max_length=50, blank=True, null=True)
    tara = models.CharField(max_length=50, default="Romania")
    
    def __str__(self):
        return self.nume
    
    class Meta:
        verbose_name_plural = "Edituri"

class Categorie(models.Model):
    id = models.AutoField(primary_key=True)
    nume = models.CharField(max_length=50, unique=True)
    descriere = models.TextField(max_length=500, blank=True, null=True)
    culoare = models.CharField(max_length=7, choices=CULOARE_ALEGERI, default='#3498db', help_text="Culoarea asociata categoriei (format hex: #RRGGBB)")
    icon = models.CharField(max_length=50, choices=ICON_ALEGERI, default='fa_book', help_text="Iconul FontAwesome asociat categoriei")
    
    def __str__(self):
        return self.nume
    
    class Meta:
        verbose_name_plural = "Categorii"

class Autor(models.Model):
    id = models.AutoField(primary_key=True)
    nume = models.CharField(max_length=50)
    prenume = models.CharField(max_length=50)
    nationalitate = models.CharField(max_length=2, choices=NATIONALITATE_ALEGERI, default = 'RO')
    data_nasterii = models.DateField(blank=True, null=True)
    
    def __str__(self):
        return self.nume

    class Meta:
        verbose_name_plural = "Autori"

class Carte(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, unique=True)
    titlu = models.CharField(max_length=50)
    pret = models.DecimalField(max_digits=5,decimal_places=2)
    stoc = models.CharField(max_length=5, choices=STATUS_STOC, default='DISP')
    id_editura = models.ForeignKey(Editura, on_delete=models.CASCADE, related_name='carti')
    id_categorie = models.ForeignKey(Categorie, on_delete=models.SET_NULL, null=True, blank=True, related_name='carti')
    autori = models.ManyToManyField(Autor, related_name='carti_scrise')
    data_adaugarii = models.DateTimeField(auto_now_add=True)
    imagine = models.ImageField(upload_to='carti/', blank=True, null=True)
    
    def __str__(self):
        return self.titlu

    class Meta:
        verbose_name_plural = "Carti"
    
class Oferta(models.Model):
    id = models.AutoField(primary_key=True)
    reducere = models.DecimalField(max_digits=4, decimal_places=2, default=0.00)
    subiect = models.CharField(max_length=200, verbose_name="Subiect email", default = '')
    mesaj = models.TextField(verbose_name="Mesaj oferta", default='')
    data_incepere = models.DateField(default=timezone.now)
    data_incheiere = models.DateField(blank=True, null=True)
    id_carte = models.ForeignKey(Carte, on_delete=models.CASCADE, related_name='oferte')
    id_categorie = models.ManyToManyField(Categorie, related_name='oferte', verbose_name="categorii")
    activa = models.BooleanField(default=True, verbose_name="activa")
    
    def __str__(self):
        return f"{self.nume} - {self.cod_promotional}"
    
    def este_valabila(self):
        if not self.activa or not self.data_incheiere:
            return False
        return self.data_incheiere >= timezone.now().date()
    
    class Meta:
        verbose_name_plural = "Oferte"

class Utilizator(AbstractUser):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    cod =models.CharField(max_length=100, null=True, blank=True)
    email_confirmat = models.BooleanField(default=False)
    telefon = models.CharField(max_length=10, help_text="Format: 07XXXXXXXX")
    tara = models.CharField(max_length=2, choices=NATIONALITATE_ALEGERI, default='RO')
    judet = models.CharField(max_length=50)
    strada = models.CharField(max_length=100, blank=True, null=True)
    gen = models.CharField(max_length=1, choices=GEN_ALEGERI, default='N')
    
    class Meta:
        verbose_name = "Utilizator"
        verbose_name_plural = "Utilizatori"
    
    def __str__(self):
        return self.username
        
class Comanda(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, unique=True)
    status = models.CharField(max_length=2, choices=STATUS_COMANDA, default='AS')
    cost = models.DecimalField(max_digits=5, decimal_places=2)
    utilizator = models.ForeignKey(Utilizator, on_delete=models.CASCADE, related_name='comanda_utilizatorului')
    produse = models.ManyToManyField(Carte, related_name='lista_produse')
    
    def __str__(self):
        return self.id

    class Meta:
        verbose_name_plural = "Comenzi"

class Review(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, unique=True)
    text_review = models.CharField(max_length=400)
    utilizator = models.ForeignKey(Utilizator, on_delete=models.CASCADE, related_name='review_utilizator')
    carte = models.ForeignKey(Carte, on_delete=models.CASCADE, related_name='review_carte')
    
    def __str__(self):
        return self.text_review

    class Meta:
        verbose_name_plural = "Review-uri"

class Rating(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False, unique=True)
    nota = models.IntegerField()
    utilizator = models.ForeignKey(Utilizator, on_delete=models.CASCADE, related_name='rating_util')
    carte = models.ForeignKey(Carte, on_delete=models.CASCADE, related_name='rating_carte')
    
    def __str__(self):
        return self.nota
    
    class Meta:
        verbose_name_plural = 'Rating-uri'

class Vizualizare(models.Model):
    utilizator = models.ForeignKey(Utilizator, on_delete=models.CASCADE, related_name='vizualizari')
    carte = models.ForeignKey(Carte, on_delete=models.CASCADE, related_name='vizualizari')
    data_vizualizare = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Vizualizare"
        verbose_name_plural = "Vizualizari"
        ordering = ['-data_vizualizare']
        indexes = [models.Index(fields=['utilizator', '-data_vizualizare']),
        ]
    
    def __str__(self):
        return f"{self.utilizator.username} - {self.carte.titlu} - {self.data_vizualizare}"
    
    @classmethod
    def adauga_vizualizare(cls, utilizator, carte, max_vizualizari=5):
        if not utilizator.is_authenticated:
            return
        
        cls.objects.create(utilizator=utilizator, carte=carte)
        
        vizualizari = cls.objects.filter(utilizator=utilizator)
        count = vizualizari.count()
    
        if count > max_vizualizari:
            vizualizari_de_sters = vizualizari[max_vizualizari:]
            ids_de_sters = [v.id for v in vizualizari_de_sters]
            cls.objects.filter(id__in=ids_de_sters).delete()

class TrimitereMail(models.Model):
    oferta = models.ForeignKey(
        Oferta,
        on_delete=models.CASCADE,
        related_name='trimiteri'
    )
    utilizator = models.ForeignKey(
        Utilizator,
        on_delete=models.CASCADE,
        related_name='mailuri_promotii'
    )
    categorie = models.ForeignKey(
        Categorie,
        on_delete=models.CASCADE
    )
    data_trimis = models.DateTimeField(auto_now_add=True)
    trimis_cu_succes = models.BooleanField(default=True)
    
    class Meta:
        verbose_name = "Trimitere Mail"
        verbose_name_plural = "Trimiteri Mailuri"
        unique_together = ['oferta', 'utilizator', 'categorie']
    
    def __str__(self):
        return f"{self.oferta.nume} -> {self.utilizator.username}"


"""
class Eveniment(models.Model):
    ..
    class Meta:
        permissions = [
            ("adauga_evenim", "Poate adauga evenimente)
        ]
"""
