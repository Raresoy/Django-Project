from django import forms
from django.core.exceptions import ValidationError
from django.utils import timezone
from .models import Editura, Categorie, Autor, STATUS_STOC, Carte, Utilizator, GEN_ALEGERI, NATIONALITATE_ALEGERI, Oferta
from decimal import Decimal
from datetime import datetime
from datetime import date
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth import authenticate
import re
import json
import os
import time
import string, random
from django.core.mail import send_mail
from django.template.loader import render_to_string
from django.conf import settings

tip_mesaj_list = [('reclamatie', 'Reclamatie'),
            ('intrebare', 'Intrebare'),
            ('review', 'Review'),
            ('cerere', 'Cerere'),
            ('programare', 'Programare')]

min_zile_tip = {
    'reclamatie': 2,
    'intrebare': 2,
    'review': 4,
    'cerere': 4,
    'programare': 2
}

class CartiFilterForm(forms.Form):
    titlu = forms.CharField(required=False, label="Titlu conține", widget=forms.TextInput(attrs={'placeholder': 'Cauta titlu...'}))

    pret_min = forms.DecimalField(required=False, min_value=0, label="Preț minim")
    pret_max = forms.DecimalField(required=False, min_value=0, label="Preț maxim")

    stoc = forms.ChoiceField(required=False, choices=[('', 'Toate')] + STATUS_STOC, label="Stoc")

    id_editura = forms.ModelChoiceField(queryset=Editura.objects.all(), required=False, label="Editura")

    id_categorie = forms.ModelChoiceField(queryset=Categorie.objects.all(), required=False, label="Categorie")

    autori = forms.ModelMultipleChoiceField(queryset=Autor.objects.all(), required=False, label="Autor(i)")

    data_min = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}), label="Data adăugării (de la)")
    data_max = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}), label="Data adăugării (până la)")
    
    item_pe_pag = forms.ChoiceField(required=False, choices=[('10','10'), ('20','20'), ('50','50'), ('100','100')], label="Produse pe pagina", initial='10')
    
    item_pe_pag_initial = forms.CharField(required=False, widget=forms.HiddenInput)

    def clean(self):
        cleaned_data = super().clean()
        pret_min = cleaned_data.get('pret_min')
        pret_max = cleaned_data.get('pret_max')
        data_min = cleaned_data.get('data_min')
        data_max = cleaned_data.get('data_max')
        
        if pret_min and pret_max and pret_min > pret_max:
            raise ValidationError(
                "Pretul minim nu poate fi mai mic decat pretul maxim"
            )
        
        if data_min and data_max and data_min > data_max:
            raise ValidationError(
                "Data de inceput nu poate fi mai mare decat cea de sfarsit"
            )
        
        if pret_max and pret_max > 99999999999:
            raise ValidationError(
                "Pretul introdus este prea mare"
            )
        
        return cleaned_data
    
def validate_varsta(valoare):
    azi = timezone.now().date()
    varsta = azi.year - valoare.year - ((azi.month, azi.day) < (valoare.month, valoare.day))
    if varsta < 18:
        raise ValidationError('Trebuie sa fiti major pentru a trimite un mesaj')

def validate_mesaj(valoare):
    cuvinte = re.findall(r'\w+', valoare)   
    if(len(cuvinte) < 5):
        raise ValidationError('Mesajul trebuie sa contina cel putin 5 cuvinte')
    if(len(cuvinte) > 100):
        raise ValidationError('Mesajul trebuie sa contina cel mult 100 de cuvinte')
    
    for cuvant in cuvinte:
        if len(cuvant) > 15:
            raise ValidationError('Cuvantul "{cuvant}" depaseste 15 caractere')

def validate_link(valoare):
    if 'http://' in valoare.lower() or 'https://' in valoare.lower():
        raise ValidationError('Textul nu poate contine link-uri')

def validate_cnp(valoare):
    if not valoare:
        return

    if not valoare.isdigit():
        raise ValidationError('CNP-ul trebuie sa contina doar cifre')
    
    if len(valoare) != 13:
        raise ValidationError('CNP-ul trebuie sa aiba exact 13 cifre')
    
    if valoare[0] not in ['1', '2', '5', '6']:
        raise ValidationError('CNP-ul nu incepe cu o cifra corespunzatoare')
    
    try:
        an = int(valoare[1:3])
        luna = int(valoare[3:5])
        zi = int(valoare[5:7])
        
        if valoare[0] in ['1', '2']:
            an += 1900
        elif valoare[0] in ['5', '6']:
            an += 2000
            
        datetime(an, luna, zi)
    
    except (ValueError, TypeError):
        raise ValidationError('CNP-ul contine o data invalida')
    
def validate_email(valoare):
    domenii_temporare = ['guerillamail.com', 'yopmail.com']
    domeniu = valoare.split('@')[-1].lower()
    if domeniu in domenii_temporare:
        raise ValidationError('Nu sunt permise adrese de email temporare')

def validate_text(valoare):
    if not valoare:
        return

    if not valoare[0].isupper():
        raise ValidationError('Textul trebuie sa inceapa cu litera mare')

    if not re.match(r'^[A-ZÎÂȘȚa-zîâșț\s\-]+$', valoare):
        raise ValidationError('Textul poate conține doar litere, spații și cratimă!')

def validate_litmare(valoare):
    if not valoare:
        return 
    
    parts = re.split(r'[\s\-]', valoare)
    for part in parts:
        if part and not part[0].isupper():
            raise ValidationError('Fiecare cuvant trebuie sa inceapa cu litera mare')

class ContactForm(forms.Form):
    nume = forms.CharField(max_length=10, label='Nume', required=True, validators=[validate_text, validate_litmare])
    prenume = forms.CharField(max_length=10, label='Prenume', required=False, validators=[validate_text, validate_litmare])
    CNP = forms.CharField(max_length=13, min_length=13, label='CNP', required=False, validators=[validate_cnp])
    data_nasterii = forms.DateField(required=True, label='Data Nasterii', widget=forms.DateInput(attrs={'type': 'date'}), validators=[validate_varsta])
    email = forms.EmailField(label='Email', required=True, validators=[validate_email])
    confirm_email = forms.EmailField(label='Confirm Email', required=True, validators=[validate_email])
    tip_mesaj = forms.ChoiceField(required=True, choices=[('', 'neselectat')] + tip_mesaj_list, label='Mesaj', initial='')
    subiect = forms.CharField(required=True, max_length=100, label='Subiect', validators=[validate_link, validate_text])
    min_zile = forms.IntegerField(max_value=30, label='Minim zile asteptare', min_value=2, help_text='Pentru review-uri/cereri minimul de zile de asteptare trebuie setat de la 4 incolo iar pentru cereri/intrebari de la 2 incolo. Maximul e 30.', required=True)
    mesaj = forms.CharField(widget=forms.Textarea, label='Mesaj', required=True, validators=[validate_mesaj, validate_link])
    
    def clean(self):
        cleaned_data = super().clean()
        email = cleaned_data.get('email')
        confirm_email = cleaned_data.get('confirm_email')
        tip_mesaj = cleaned_data.get('tip_mesaj')
        min_zile = cleaned_data.get('min_zile')
        mesaj = cleaned_data.get('mesaj')
        nume = cleaned_data.get('nume')
        cnp = cleaned_data.get('CNP')
        data_nasterii = cleaned_data.get('data_nasterii')
        
        if email and confirm_email and email != confirm_email:
            raise ValidationError('Adresele de email nu coincid')
        
        if tip_mesaj == '':
            raise ValidationError('Trebuie sa selectati un tip de mesaj')
        
        if mesaj and nume:
            cuvinte = re.findall(r'\w+', mesaj)
            if cuvinte:
                ultim_cuvant = cuvinte[-1]
                if ultim_cuvant.lower() != nume.lower():
                    raise ValidationError('Mesajul trebuie sa se termine cu numele dumneavoastra ca semnatura')
        
        if tip_mesaj and tip_mesaj != '' and min_zile:
            min_necesar = min_zile_tip.get(tip_mesaj, 2)
            if min_zile < min_necesar:
                raise ValidationError(f'Pentru tipul de mesaj "{dict(tip_mesaj_list)[tip_mesaj]}", ' f'minimul de zile de asteptare este {min_necesar}')
            
        
        return cleaned_data

    def proceseaza_date(self, ip_address):
        cleaned_data = self.cleaned_data.copy()
        data_nasterii = cleaned_data['data_nasterii']
        azi = timezone.now().date()
        
        ani = azi.year - data_nasterii.year
        luni = azi.month - data_nasterii.month
        
        if luni < 0:
            ani -= 1
            luni += 12
            
        if azi.day < data_nasterii.day:
            luni -= 1
            if luni < 0:
                ani -= 1
                luni += 12
        
        cleaned_data['varsta'] = f"{ani} ani si {luni} luni"
        del cleaned_data['data_nasterii']
        
        mesaj = cleaned_data['mesaj']
        mesaj = mesaj.replace('\n', ' ').replace('\r', ' ')
        mesaj = re.sub(r'\s+', ' ', mesaj)    
        mesaj = re.sub(r'([.!?]+)\s+([a-zîâșț])', lambda m: m.group(1) + ' ' + m.group(2).upper(), mesaj)
        mesaj = re.sub(r'(\.\.\.)\s+([a-zîâșț])', lambda m: m.group(1) + ' ' + m.group(2).upper(), mesaj)
        
        cleaned_data['mesaj'] = mesaj
        
        tip_mesaj = cleaned_data['tip_mesaj']
        min_zile = cleaned_data['min_zile']
        min_necesar = min_zile_tip.get(tip_mesaj, 2)
        
        if min_zile == min_necesar:
            cleaned_data['urgent'] = True
        else:
            cleaned_data['urgent'] = False
        
        if 'confirm_email' in cleaned_data:
            del cleaned_data['confirm_email']
        
        cleaned_data['ip_address'] = ip_address
        cleaned_data['data_sosire'] = timezone.now().strftime('%Y-%m-%d %H:%M:%S')
        cleaned_data['timestamp'] = int(time.time())
        
        return cleaned_data
    
    def salveaza_mesaj(self, ip_address):
        date_procesate = self.proceseaza_date(ip_address)
    
        mesaje_dir = os.path.join(os.path.dirname(__file__), 'Mesaje')
        os.makedirs(mesaje_dir, exist_ok=True)
        
        timestamp = date_procesate['timestamp']
        if date_procesate['urgent']:
            nume_fisier = f"mesaj_{timestamp}_urgent.json"
        else:
            nume_fisier = f"mesaj_{timestamp}.json"
        
        cale_fisier = os.path.join(mesaje_dir, nume_fisier)
        
        date_json = {}
        for key, value in date_procesate.items():
            if hasattr(value, 'strftime'):  
                date_json[key] = value.strftime('%Y-%m-%d')
            else:
                date_json[key] = str(value) if not isinstance(value, (str, int, bool, float, list, dict)) else value
        
        with open(cale_fisier, 'w', encoding='utf-8') as f:
            json.dump(date_json, f, ensure_ascii=False, indent=4)
        
        return nume_fisier
    
    
def validate_numar_pozitiv(valoare):
    if valoare <= 0:
        raise ValidationError('Valoarea trebuie sa fie pozitiva')
    
def validate_incepe_cu_majuscula(valoare):
    if not valoare or not valoare[0].isupper():
        return ValidationError('Textul trebuie sa inceapa cu litera mare')

def validate_fara_caractere_speciale(valoare):
    if re.search(r'[<>{}[\]\\]', valoare):
        raise ValidationError('Titlul nu poate contine caractere speciale')

class CarteModelForm(forms.ModelForm):
    pret_achizitie = forms.DecimalField(max_digits=10, decimal_places=2, label='Pret achizitie', validators=[validate_numar_pozitiv])
    adaos_procent = forms.DecimalField(max_digits=5, decimal_places=2, label='Adaos comercial', validators=[validate_numar_pozitiv])
    cantitate_initiala = forms.IntegerField(min_value=0, label='Cantitate initiala in stoc')
    
    class Meta:
        model = Carte 
        fields = ['titlu', 'id_editura', 'id_categorie', 'autori', 'imagine']
        labels = {
            'titlu': 'Titlu complet al cartii',
            'id_editura': 'Editura',
            'id_categorie': 'Categorie literara',
            'autori': 'Autor(i) - selectati unul sau mai multi',
            'imagine': 'Imagine coperta'
        }
        
        help_text = {
            'titlu': 'Introduceti titlul complet al cartii(max 50 caractere, incepe cu majuscula)',
            'autori': 'Tineti apasat ctrl pentru selectie multipla',
            
        }
        
        widgets = {
            'titlu': forms.TextInput(attrs={
                'placeholder': 'ex: Moromeții',
                'class': 'form-control',
                'maxlength': '50'
            }),
            'id_editura': forms.Select(attrs={
                'class': 'form-control'
            }),
            'id_categorie': forms.Select(attrs={
                'class': 'form-control'
            }),
            'autori': forms.SelectMultiple(attrs={
                'class': 'form-control',
                'size': '6'
            }),
            'imagine': forms.FileInput(attrs={
                'class': 'form-control',
                'accept': 'image/*'
            })
        }
        
    def clean_titlu(self):
        titlu = self.cleaned_data.get('titlu')
            
        if len(titlu) < 2:
            raise ValidationError('Titlul trebuie sa aiba cel putin 2 caractere')
            
        if len(titlu) > 50:
            raise ValidationError('Titlul are cel mult 50 de caractere')
            
        if Carte.objects.filter(titlu__iexact=titlu).exists():
            raise ValidationError('Exista deja o carte cu acest titlu')
            
        return titlu

    def clean_pret_achizitie(self):
        pret = self.cleaned_data.get('pret_achizitie')
            
        if pret < Decimal('1.00'):
            raise ValidationError('Pretul de achizitie este prea mic')

        if pret > Decimal('5000'):
            raise ValidationError('Pretul de achizitie este prea mare')
        return pret
        
    def clean_adaos_procent(self):
        adaos = self.cleaned_data.get('adaos_procent')
            
        if adaos < Decimal('10'):
            raise ValidationError('Adaosul comercial trebuie sa fie minim 10%')
        if adaos > Decimal('100'):
            raise ValidationError('Adaoasul comercial este prea mare')
            
        return adaos
        
    def clean_cantitate_initiala(self):
        cantitate = self.cleaned_data.get('cantitate_initiala')
            
        if cantitate > 10000:
            raise ValidationError('Cantitatea este prea mare')
        return cantitate
        
    def clean_imagine(self):
        imagine = self.cleaned_data.get('imagine')
        if imagine:
            if imagine.size > 5 * 1024 * 1024:
                raise ValidationError('Imaginea este prea mare')
                
        extensii_valide = ['.jpg', '.jpeg', '.png', '.webp']
        ext = os.path.splitext(imagine.name)[1].lower()
        if ext not in extensii_valide:
            raise ValidationError('Format invalid')
        return imagine

    def clean(self):
        cleaned_data = super().clean()

        pret_achizitie = cleaned_data.get('pret_achizitie')
        adaos_procent = cleaned_data.get('adaos_procent')
        cantitate_initiala = cleaned_data.get('cantitate_initiala')
        titlu = cleaned_data.get('titlu')
            
        if pret_achizitie and adaos_procent and cantitate_initiala is not None and titlu:
            pret_final = pret_achizitie * (1 + adaos_procent / Decimal('100'))
            if len(titlu) > 30 and adaos_procent < Decimal('15'):
                raise ValidationError('Pentru carti cu titlu lung, adaosul este minim 15%')
            
        if cantitate_initiala > 100 and adaos_procent < Decimal('10'):
            raise ValidationError('Pentru cantitati mari adaosul trebuie sa fie minim 10%')
            
        if cantitate_initiala < 10 and cantitate_initiala > 0 and adaos_procent < Decimal('25'):
            raise ValidationError('Pentru cantitati mici adaosul trebuie sa fie minim 25%')

        if pret_final < Decimal('5.00'):
            raise ValidationError('Pretul final calculat este sub pragul minim')
            
        if pret_final > Decimal('999.99'):
            raise ValidationError('Pretul final calculat depaseste limita maxima')
            
        return cleaned_data
    
    def save(self, commit=True):
        carte = super().save(commit=False)
        pret_achizitie = self.cleaned_data['pret_achizitie']
        adaos_procent = self.cleaned_data['adaos_procent']
        cantitate_initiala = self.cleaned_data['cantiate_initiala']
        
        carte.pret = pret_achizitie * (1 + adaos_procent / Decimal('100'))
        carte.pret = carte.pret.quantize(Decimal('0.01'))
        
        if cantitate_initiala > 50:
            carte.stoc = 'DISP'
        elif cantitate_initiala > 0:
            carte.stoc = 'LIMIT'
        else:
            carte.stoc = 'EPUI'
        
        if commit:
            carte.save()
            self.save_m2m()
        
        return carte

CarteModelForm.base_fields['titlu'].validators.extend([
    validate_incepe_cu_majuscula,      
    validate_fara_caractere_speciale    
])

def validate_telefon(val):
    if not val:
        return
    
    if not val.isdigit():
        raise ValidationError('Numarul de telefon trebuie sa contina doar cifre')
    
    if len(val) != 10:
        raise ValidationError('Numarul de telefon trebuie sa contina 10 cifre')
    if not val.startswith('07'):
        raise ValidationError('Numar de telefon invalid')

def validate_parola(val):
    
    if len(val) < 8:
        raise ValidationError('Parola trebuie sa aiba cel putin 8 caractere')
    count_lit_mare = 0
    count_lit_mica = 0
    count_cifra = 0
    for char in val:
        if char.isupper():
            count_lit_mare += 1
        if char.islower():
            count_lit_mica += 1
        if char >= '0' and char <= '9':
            count_cifra += 1
        
    if count_lit_mare == 0:
        raise ValidationError('Parola trebuie sa aiba cel putin o litera mare')
    if count_lit_mica == 0:
        raise ValidationError('Parola trebuie sa contina cel putin o litera mica')
    if count_cifra == 0:
        raise ValidationError('Parola trebuie sa contina cel putin o cifra')

def validate_username(val):
    if not val:
        return
    
    if not val.isalpha():
        raise ValidationError('Username-ul trebuie sa contina doar litere')
    
    if len(val) < 3:
        raise ValidationError('Username-ul este prea scurt')

def validate_judet(valoare):
    judete_ro = [
        'Alba', 'Arad', 'Arges', 'Bacau', 'Bihor', 'Bistrita-Nasaud', 'Botosani',
        'Brasov', 'Braila', 'Buzau', 'Caras-Severin', 'Calarasi', 'Cluj', 'Constanta',
        'Covasna', 'Dambovita', 'Dolj', 'Galati', 'Giurgiu', 'Gorj', 'Harghita',
        'Hunedoara', 'Ialomita', 'Iasi', 'Ilfov', 'Maramures', 'Mehedinti', 'Mures',
        'Neamt', 'Olt', 'Prahova', 'Satu Mare', 'Salaj', 'Sibiu', 'Suceava',
        'Teleorman', 'Timis', 'Tulcea', 'Vaslui', 'Valcea', 'Vrancea', 'Bucuresti'
    ]
    
    if valoare and valoare not in judete_ro:
        raise ValidationError(f'Județul "{valoare}" nu este valid. Vă rugăm selectați din listă.')

def genereaza_cod_confirmare():
    caractere = string.ascii_letters + string.digits
    return ''.join(random.choice(caractere) for _ in range(20))

class RegistrationForm(UserCreationForm):
    username = forms.CharField(
        max_length=150,
        required=True,
        label='Username',
        validators=[validate_username],
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'doar litere, minim 3 caractere'
        })
    )
    
    email = forms.EmailField(
        required=True,
        label='Email',
        widget=forms.EmailInput(attrs={
            'class': 'form-control',
            'placeholder': 'exemplu@email.com'
        })
    )
    
    first_name = forms.CharField(
        max_length=30,
        required=True,
        label='Prenume',
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    
    last_name = forms.CharField(
        max_length=30,
        required=True,
        label='Nume',
        widget=forms.TextInput(attrs={'class': 'form-control'})
    )
    
    password1 = forms.CharField(
        label='Parolă',
        strip=False,
        widget=forms.PasswordInput(attrs={'class': 'form-control'}),
        validators=[validate_parola],
        help_text='Minim 8 caractere, cel puțin o literă mare, o literă mică și o cifră'
    )
    
    password2 = forms.CharField(
        label='Confirmă parola',
        strip=False,
        widget=forms.PasswordInput(attrs={'class': 'form-control'})
    )
    
    telefon = forms.CharField(
        max_length=10,
        required=True,
        label='Telefon',
        validators=[validate_telefon],
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': '07XXXXXXXX'
        })
    )
    
    tara = forms.ChoiceField(
        choices=NATIONALITATE_ALEGERI,
        required=True,
        label='Țara',
        initial='RO',
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    judet = forms.CharField(
        max_length=50,
        required=True,
        label='Județ',
        validators=[validate_judet],
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'ex: Cluj, Bucuresti'
        })
    )
    
    strada = forms.CharField(
        max_length=100,
        required=False,
        label='Strada (opțional)',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Str. Exemplu, nr. 10'
        })
    )
    
    gen = forms.ChoiceField(
        choices=GEN_ALEGERI,
        required=False,
        label='Gen',
        initial='N',
        widget=forms.Select(attrs={'class': 'form-control'})
    )
    
    class Meta:
        model = Utilizator
        fields = [
            'username', 'email', 'first_name', 'last_name',
            'password1', 'password2', 'telefon', 'tara', 
            'judet', 'strada', 'gen'
        ]
    
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if Utilizator.objects.filter(email=email).exists():
            raise ValidationError('Acest email este deja înregistrat')
        return email
    
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if Utilizator.objects.filter(username=username).exists():
            raise ValidationError('Acest username este deja folosit')
        return username
    
    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.first_name = self.cleaned_data['first_name']
        user.last_name = self.cleaned_data['last_name']
        user.telefon = self.cleaned_data['telefon']
        user.tara = self.cleaned_data['tara']
        user.judet = self.cleaned_data['judet']
        user.strada = self.cleaned_data.get('strada', '')
        user.gen = self.cleaned_data.get('gen', 'N')
        user.cod = genereaza_cod_confirmare()
        user.email_confirmat = False
        
        if commit:
            user.save()
            self.trimite_email_confirmare(user)
        return user

    def trimite_email_confirmare(self, user):
        subiect = 'Confirma-ti adresa de email'
        link_confimare = f"{settings.SITE_URL}/confirma_email/{user.cod}/"
        mesaj_html = render_to_string('lab1/email_confirmare.html', {
            'user': user,
            'link_confirmare': link_confimare,
        })
        send_mail(
            subiect,
            '',
            settings.DEFAULT_FROM_EMAIL,
            [user.email],
            html_message=mesaj_html,
            fail_silently=False
        )

class CustomLoginForm(AuthenticationForm):
    username = forms.CharField(
        label='Username',
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Introduceți username-ul',
            'autofocus': True
        })
    )
    
    password = forms.CharField(
        label='Parolă',
        strip=False,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Introduceți parola'
        })
    )
    
    remember_me = forms.BooleanField(
        required=False,
        initial=False,
        label='Ține-mă minte timp de o zi',
        widget=forms.CheckboxInput(attrs={
            'class': 'form-check-input'
        })
    )
    
    error_messages = {
        'invalid_login': 'Username sau parolă incorectă. Vă rugăm încercați din nou.',
        'inactive': 'Acest cont este inactiv.',
        'email_neconfirmat': 'Te rugam sa iti confirmi adresa de email'
    }
    
    def confirm_login_allowed(self, user):
        if not user.email_confirmat:
            raise ValidationError(self.error_messages['email_neconfirmat'], code='email_neconfirmat')
        
        if not user.is_active:
            raise ValidationError(self.error_messages['inactive'], code='inactive')
    
class ChangePasswordForm(forms.Form):
    old_password = forms.CharField(
        label='Parola curentă',
        strip=False,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Introduceți parola curentă'
        })
    )
    
    new_password1 = forms.CharField(
        label='Parola nouă',
        strip=False,
        validators=[validate_parola],
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Introduceți parola nouă'
        }),
        help_text='Minim 8 caractere, cel puțin o literă mare, o literă mică și o cifră'
    )
    
    new_password2 = forms.CharField(
        label='Confirmă parola nouă',
        strip=False,
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Confirmați parola nouă'
        })
    )
    
    def __init__(self, user, *args, **kwargs):
        self.user = user
        super().__init__(*args, **kwargs)
    
    def clean_old_password(self):
        old_password = self.cleaned_data.get('old_password')
        if not self.user.check_password(old_password):
            raise ValidationError('Parola curentă este incorectă')
        return old_password
    
    def clean(self):
        cleaned_data = super().clean()
        new_password1 = cleaned_data.get('new_password1')
        new_password2 = cleaned_data.get('new_password2')
        
        if new_password1 and new_password2:
            if new_password1 != new_password2:
                raise ValidationError('Parolele noi nu coincid')
        
        return cleaned_data
    
    def save(self, commit=True):
        password = self.cleaned_data['new_password1']
        self.user.set_password(password)
        if commit:
            self.user.save()
        return self.user
    
def genereaza_cod_promotional():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=10))

class OfertaForm(forms.ModelForm):
    categorii = forms.ModelMultipleChoiceField(
        queryset=Categorie.objects.filter(
            nume__in=['Ficțiune Științifică', 'Programare']
        ),
        widget=forms.CheckboxSelectMultiple,
        required=True,
        label='Categorii',
        help_text='Selectează categoriile pentru care vrei să trimiți oferta (doar categoriile cu template)',
        initial=lambda: Categorie.objects.filter(nume__in=['Ficțiune Științifică', 'Programare'])
    )
    
    nume = forms.CharField(
        max_length=200,
        required=True,
        label='Nume Ofertă',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'ex: Black Friday Programare'
        })
    )
    
    subiect = forms.CharField(
        max_length=200,
        required=True,
        label='Subiect Email',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'ex: Ofertă specială la cărți de programare'
        })
    )
    
    mesaj = forms.CharField(
        required=True,
        label='Mesaj Ofertă',
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 5,
            'placeholder': 'Scrie mesajul ofertei...'
        }),
        help_text='Acest mesaj va fi inclus în template-ul specific fiecărei categorii'
    )
    
    reducere = forms.DecimalField(
        min_value=1,
        max_value=100,
        decimal_places=2,
        required=True,
        label='Discount (%)',
        initial=10,
        widget=forms.NumberInput(attrs={
            'class': 'form-control',
            'placeholder': '10.00',
            'step': '0.01'
        })
    )
    
    data_incheiere = forms.DateField(
        required=True,
        label='Data Încheierii',
        widget=forms.DateInput(attrs={
            'class': 'form-control',
            'type': 'date'
        }),
        help_text='Data până când este valabilă oferta'
    )
    
    cod_promotional = forms.CharField(
        max_length=50,
        required=False,
        label='Cod Promoțional (opțional)',
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Se va genera automat dacă nu completați'
        }),
        help_text='Lasă gol pentru generare automată'
    )
    
    class Meta:
        model = Oferta
        fields = ['nume', 'subiect', 'mesaj', 'reducere', 
                'data_incheiere', 'cod_promotional', 'categorii']
    
    def clean_cod_promotional(self):
        cod = self.cleaned_data.get('cod_promotional')
        
        if not cod:
            cod = genereaza_cod_promotional()
        
        if Oferta.objects.filter(cod_promotional=cod).exists():
            raise forms.ValidationError('Acest cod promoțional există deja!')
        
        return cod
    
    def clean_data_incheiere(self):
        data = self.cleaned_data.get('data_incheiere')
        if data and data <= timezone.now().date():
            raise forms.ValidationError('Data încheierii trebuie să fie în viitor!')
        return data
    
    def save(self, commit=True):
        oferta = super().save(commit=False)
        oferta.data_incepere = timezone.now().date()
        oferta.activa = True
        
        if commit:
            oferta.save()
            self.save_m2m()
        
        return oferta

