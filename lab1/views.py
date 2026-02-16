from django.http import HttpResponse
from datetime import datetime
from urllib.parse import urlparse
from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator
from .models import Carte
from .models import Categorie, Utilizator, Oferta, Vizualizare, TrimitereMail
from .forms import CartiFilterForm, RegistrationForm, CustomLoginForm, ChangePasswordForm, OfertaForm, ContactForm
from collections import Counter
from urllib.parse import urlencode
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.mail import send_mass_mail
from django.template.loader import render_to_string
from django.db.models import Count

from lab1 import models

accesari = []
counter = 0


def log_request(pagina, ip):
    global counter
    counter += 1
    accesari.append({
        "id": counter,
        "pagina": pagina,
        "ip": ip,
        "ora": datetime.now().strftime("%d-%m-%Y %H:%M:%S")
    })


def index(request):
    log_request("/", request.META.get("REMOTE_ADDR", "necunoscut"))
    return HttpResponse("""
        <html>
        <title>READ</title>
        <h1>Descriere</h1>
        <p>READ este un magazin online dedicat vânzării de cărți din diverse domenii — literatură, dezvoltare personală, educație, știință, artă și altele.</p>
        </html>
    """)


zile = ["Luni", "Marti", "Miercuri", "Joi", "Vineri", "Sambata", "Duminica"]
luni = ["Ianuarie", "Februarie", "Martie", "Aprilie", "Mai", "Iunie", "Iulie",
        "August", "Septembrie", "Octombrie", "Noiembrie", "Decembrie"]


def afis_data(aux):
    acum = datetime.now()
    zi_sapt = zile[acum.weekday()]
    zi = acum.day
    luna = luni[acum.month - 1]
    an = acum.year
    ora = acum.strftime("%H:%M:%S")

    if aux == "zi":
        data_finala = f'{zi} {luna} {an}'
    elif aux == "timp":
        data_finala = ora
    else:
        data_finala = f'{zi_sapt}, {zi} {luna} {an}, {ora}'

    return f"<h2>Data si ora</h2><p>{data_finala}</p>"


class Accesare:
    contor = 0

    def __init__(self, ip_client, url, data):
        self.ip_client = ip_client
        self.url_val = url
        Accesare.contor += 1
        self.id = Accesare.contor
        if isinstance(data, str):
            try:
                self.data_val = datetime.strptime(data, "%Y-%m-%d %H:%M:%S")
            except ValueError:
                self.data_val = datetime.now()
        else:
            self.data_val = data

    def url(self):
        return self.url_val

    def data(self):
        return self.data_val.strftime("%d-%m-%Y %H:%M:%S")

    def pagina(self):
        return urlparse(self.url_val).path


def info(request):
    log_request("/info", request.META.get("REMOTE_ADDR", "necunoscut"))
    sectiune_data = ""
    aux = request.GET.get("data")

    if aux is not None:
        sectiune_data = afis_data(aux)

    numar_parametri = len(request.GET)
    nume_parametri = list(request.GET.keys())
    
    parametri_html = f"<h2>Parametri</h2><p>Număr de parametri: {numar_parametri}</p>"
    if numar_parametri > 0:
        parametri_html += "<ul>"
        for p in nume_parametri:
            parametri_html += f"<li>{p}</li>"
        parametri_html += "</ul>"
    else:
        parametri_html += "<p>Nu s-au transmis parametrii</p>"


    return HttpResponse(f"""
        <title>Informatii despre proiect</title>
        <h1>Informatii despre proiect</h1>
        {sectiune_data}
        {parametri_html}
    """)



def log(request):
    log_request("/log", request.META.get("REMOTE_ADDR", "necunoscut"))

    ultimele = request.GET.get("ultimele")
    accesari_param = request.GET.get("accesari")
    iduri_param = request.GET.getlist("iduri")
    dubluri_param = request.GET.get("dubluri", "false").lower()
    tabel_param = request.GET.get("tabel")
    
    mesaj = None
    lista_afisata = accesari

    if ultimele is not None:
        try:
            n = int(ultimele)
            if n <= 0:
                raise ValueError
        except ValueError:
            return HttpResponse("<p style='color:red'>Eroare: parametrul 'ultimele' trebuie să fie un număr întreg pozitiv.</p>")

        total = len(accesari)
        if n > total:
            lista_afisata = accesari
            mesaj = f"Exista doar {total} accesari fata de {n} accesari cerute."
        else:
            lista_afisata = accesari[-n:]
    
    if iduri_param:
        iduri_list = []
        for parte in iduri_param:
            for id_str in parte.split(","):
                id_str = id_str.strip()
                if id_str.isdigit():
                    iduri_list.append(int(id_str))
    
        if dubluri_param != "true":
            seen = set()
            iduri_finale = []
            for x in iduri_list:
                if x not in seen:
                    iduri_finale.append(x)
                    seen.add(x)
        else:
            iduri_finale = iduri_list
        
        lista_afisata = []
        for id_cautat in iduri_finale:
            acc = next((a for a in accesari if a["id"] == id_cautat), None)
            if acc:
                lista_afisata.append(acc)

    
    continut = "<h1>Accesari:</h1>"

    if not tabel_param:
        if lista_afisata:
            for acc in lista_afisata:
                continut += f"ID: {acc['id']}, Pagina: {acc['pagina']}, IP: {acc['ip']}, Ora: {acc['ora']}<br>"
        else:
            continut += "Nu exista accesari inregistrate.<br>"
    else:
        continut += "<h2>Tabel accesari</h2>"
        coloane_valide = ["id", "pagina", "ip", "ora"]
        
        if tabel_param == "tot":
            coloane_afisate = coloane_valide
        else:
            coloane_afisate = [c.strip() for c in tabel_param.split(",") if c.strip() in coloane_valide]   
            
        if not coloane_afisate:
            return HttpResponse("<p style='color:red'>Eroare: nicio coloană validă specificată pentru parametrul 'tabel'.</p>")

        continut += "<table border='1' cellspacing='0' cellpadding='5' style='border-collapse: collapse;'>"
        continut += "<tr>" + "".join(f"<th>{col.upper()}</th>" for col in coloane_afisate) + "</tr>"
        
        for acc in lista_afisata:
            continut += "<tr>"
            for col in coloane_afisate:
                continut += f"<td>{acc[col]}</td>"
            continut += "</tr>"
        
        continut += "</table>"    
            

    if mesaj:
        continut += f"<p style='color:red;'>{mesaj}</p>"

    if accesari_param == "nr":
        continut += f"<hr><h2>Numar total de accesari:</h2> <p>{len(accesari)}</p>"
    
    if accesari_param == "detalii":
        continut += "<hr><h2>Detalii accesari:</h2><ul>"
        for acc in accesari:
            continut += f"<li>{acc['ora']}</li>"
        continut += "</ul>"
    
    if accesari:
        counter_pagini = Counter([a["pagina"] for a in accesari])
        pagina_max = max(counter_pagini, key=counter_pagini.get)
        pagina_min = min(counter_pagini, key=counter_pagini.get)

        continut += "<hr><h2>Statistici accesari:</h2>"
        continut += f"<p><b>Pagina cea mai accesata:</b> {pagina_max} ({counter_pagini[pagina_max]} accesari)</p>"
        continut += f"<p><b>Pagina cea mai putin accesata:</b> {pagina_min} ({counter_pagini[pagina_min]} accesari)</p>"

    return HttpResponse(continut)


def afis_template(request):
    return render(request, "lab1/exemplu_simplu.html", {"param": "valoare parametru"})

def lista_carti(request):
    log_request("/carti", request.META.get("REMOTE_ADDR", "necunoscut"))
    
    params = request.GET.copy()
    params.pop('page', None)
    parametru = request.GET.get("sort")
    
    categorii_list = Categorie.objects.all().order_by('nume')
    curent = '10'
    
    carti_list = Carte.objects.select_related('id_categorie', 'id_editura').prefetch_related('autori').all()
    
    form = CartiFilterForm(request.GET)
    
    if parametru == 'a':
        carti_list = carti_list.order_by('titlu')
    elif parametru == 'd':
        carti_list = carti_list.order_by('-titlu')
    else:
        carti_list = carti_list.order_by('titlu')
        
    schimbare_paginare = False
    
    if form.is_valid():
        if form.cleaned_data['titlu']:
            carti_list = carti_list.filter(titlu__icontains=form.cleaned_data['titlu'])
        if form.cleaned_data['pret_min'] is not None:
            carti_list = carti_list.filter(pret__gte=form.cleaned_data['pret_min'])
        if form.cleaned_data['pret_max'] is not None:
            carti_list = carti_list.filter(pret__lte=form.cleaned_data['pret_max'])
        if form.cleaned_data['stoc']:
            carti_list = carti_list.filter(stoc=form.cleaned_data['stoc'])
        if form.cleaned_data['id_editura']:
            carti_list = carti_list.filter(id_editura=form.cleaned_data['id_editura'])
        if form.cleaned_data['id_categorie']:
            carti_list = carti_list.filter(id_categorie=form.cleaned_data['id_categorie'])
        if form.cleaned_data['autori']:
            carti_list = carti_list.filter(autori__in=form.cleaned_data['autori']).distinct()
        if form.cleaned_data['data_min']:
            carti_list = carti_list.filter(data_adaugarii__date__gte=form.cleaned_data['data_min'])
        if form.cleaned_data['data_max']:
            carti_list = carti_list.filter(data_adaugarii__date__lte=form.cleaned_data['data_max'])
        curent = form.cleaned_data.get('item_pe_pag') or '10'
        initial = form.cleaned_data.get('item_pe_pag_initial') or '10'
        
        if curent != initial:
            schimbare_paginare = True
    
    paginator = Paginator(carti_list, curent)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    
    return render(request, 'lab1/carti_list.html', {
        'form': form,
        'page_obj': page_obj,
        'categorii_list': categorii_list,
        'sort_param': parametru,
        'schimbare_paginare': schimbare_paginare,
        'querystring': params.urlencode(),
        'item_pe_pag': curent
    })

    
    

def detalii_carte(request, id):
    log_request(f"/carti/{id}", request.META.get("REMOTE_ADDR", "necunoscut"))
    
    categorii_list = Categorie.objects.all().order_by('nume')

    carte = get_object_or_404(Carte, id=id)
    
    return render(request, 'lab1/detalii_carte.html', {
        'carte': carte,
        'categorii_list': categorii_list
    })

def categorii(request, nume_categorie):
    log_request(f"/categorie/{nume_categorie}", request.META.get("REMOTE_ADDR", "necunoscut"))
    
    categorie = get_object_or_404(Categorie, nume=nume_categorie)
    
    params = request.GET.copy()
    params.pop('page', None)
    
    
    
    carti_list = categorie.carti.select_related('id_editura').prefetch_related('autori').all().order_by('titlu')
    
    form = CartiFilterForm(request.GET)
    curent = '10'
    
    schimbare_paginare = False
    
    if form.is_valid():
        if form.cleaned_data['titlu']:
            carti_list = carti_list.filter(titlu__icontains=form.cleaned_data['titlu'])
        if form.cleaned_data['pret_min'] is not None:
            carti_list = carti_list.filter(pret__gte=form.cleaned_data['pret_min'])
        if form.cleaned_data['pret_max'] is not None:
            carti_list = carti_list.filter(pret__lte=form.cleaned_data['pret_max'])
        if form.cleaned_data['stoc']:
            carti_list = carti_list.filter(stoc=form.cleaned_data['stoc'])
        if form.cleaned_data['id_editura']:
            carti_list = carti_list.filter(id_editura=form.cleaned_data['id_editura'])
        categorie_fixa = request.GET.get('categorie_fixa')
        if categorie_fixa and str(form.cleaned_data['id_categorie'].id) != categorie_fixa:
                categorie_error = "⚠️ Nu poți modifica categoria pe această pagină! Categoria este fixată la '{}'.".format(categorie.nume)
                form.cleaned_data['id_categorie'] = categorie
        if form.cleaned_data['autori']:
            carti_list = carti_list.filter(autori__in=form.cleaned_data['autori']).distinct()
        if form.cleaned_data['data_min']:
            carti_list = carti_list.filter(data_adaugarii__date__gte=form.cleaned_data['data_min'])
        if form.cleaned_data['data_max']:
            carti_list = carti_list.filter(data_adaugarii__date__lte=form.cleaned_data['data_max'])
        curent = form.cleaned_data.get('item_pe_pag') or '10'
        initial = form.cleaned_data.get('item_pe_pag_initial') or '10'
    
        if curent != initial:
            schimbare_paginare = True
    
    categorii_list = Categorie.objects.all().order_by('nume')
    
    paginator = Paginator(carti_list, curent)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    return render(request, 'lab1/categorii.html', {
        'form': form,
        'categorie_curenta': categorie,
        'page_obj': page_obj,
        'categorii_list': categorii_list,
        'item_pe_pag': curent,
        'querystring': params.urlencode(),
        'schimbare_paginare': schimbare_paginare,
    })

def contact(request):
    mesaj_salvat = None

    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            ip_address = request.META.get('REMOTE_ADDR')
            nume_fisier = form.salveaza_mesaj(ip_address)
            mesaj_salvat = f"Mesajul a fost salvat cu succes: {nume_fisier}"
            form = ContactForm()  

    else:
        form = ContactForm()

    return render(request, 'lab1/contact.html', {
        'form': form,
        'mesaj_salvat': mesaj_salvat
    })

def register_view(request):
    if request.user.is_authenticated:
        return redirect('profile')
    
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            messages.success(request, f'Contul a fost creat cu succes! Bun venit, {user.username}!')
            login(request, user)
            return redirect('profile')
        else:
            messages.error(request, 'Vă rugăm corectați erorile de mai jos.')
    else:
        form = RegistrationForm()
    
    return render(request, 'lab1/register.html', {'form': form})

def login_view(request):
    if request.user.is_authenticated:
        return redirect('profile')
    
    if request.method == 'POST':
        form = CustomLoginForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            remember_me = form.cleaned_data.get('remember_me')
            
            user = authenticate(username=username, password=password)
            
            if user is not None:
                login(request, user)
                
                if remember_me:
                    request.session.set_expiry(86400)  
                    messages.success(request, f'Bine ai revenit, {user.username}! Sesiune activă 24h.')
                else:
                    request.session.set_expiry(0)  
                    messages.success(request, f'Bine ai revenit, {user.username}!')
                
                request.session['user_data'] = {
                    'username': user.username,
                    'email': user.email,
                    'first_name': user.first_name,
                    'last_name': user.last_name,
                    'telefon': user.telefon,
                    'tara': user.get_tara_display(),
                    'judet': user.judet,
                    'strada': user.strada if user.strada else 'Nu este setată',
                    'gen': user.get_gen_display(),
                }
                
                return redirect('profile')
            else:
                messages.error(request, 'Username sau parolă incorectă.')
        else:
            messages.error(request, 'Vă rugăm corectați erorile de mai jos.')
    else:
        form = CustomLoginForm()
    
    return render(request, 'lab1/login.html', {'form': form})


@login_required
def profile_view(request):
    user = request.user
    user_data = request.session.get('user_data', {})
    
    if not user_data:
        user_data = {
            'username': user.username,
            'email': user.email,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'telefon': user.telefon,
            'tara': user.get_tara_display(),
            'judet': user.judet,
            'strada': user.strada if user.strada else 'Nu este setată',
            'gen': user.get_gen_display(),
        }
        request.session['user_data'] = user_data
    
    context = {
        'user': user,
        'user_data': user_data
    }
    
    return render(request, 'lab1/profile.html', context)

@login_required
def logout_view(request):
    username = request.user.username
    logout(request)
    messages.info(request, f'La revedere, {username}! Te-ai deconectat cu succes.')
    return redirect('login')

@login_required
def change_password_view(request):
    if request.method == 'POST':
        form = ChangePasswordForm(user=request.user, data=request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Parola a fost schimbată cu succes!')
            
            user = authenticate(
                username=request.user.username,
                password=form.cleaned_data['new_password1']
            )
            if user:
                login(request, user)
            
            return redirect('profile')
        else:
            messages.error(request, 'Vă rugăm corectați erorile de mai jos.')
    else:
        form = ChangePasswordForm(user=request.user)
    
    return render(request, 'lab1/change_pass.html', {'form': form})  

def confirma_email(request, cod):
    try:
        user = Utilizator.objects.get(cod=cod)
        if user.email_confirmat:
            messages.info(request, 'Email-ul tau a fost deja confirmat')
        else:
            user.email_confirmat = True
            user.save()
            messages.success(request, 'Email-ul tau a fost confirmat cu succes')
        
        return render(request, 'lab1/confirmare_email_succes.html', {'user': user})

    except Utilizator.DoesNotExist:
        messages.error(request, 'Link de confirmare invalid sau expirat')
        return render(request, 'lab1/confirmare_email_error.html ')
    
def detalii_carte(request, id):
    log_request(f"/carti/{id}", request.META.get("REMOTE_ADDR", "necunoscut"))
    
    categorii_list = Categorie.objects.all().order_by('nume')
    carte = get_object_or_404(Carte, id=id)

    if request.user.is_authenticated:
        Vizualizare.adauga_vizualizare(request.user, carte, max_vizualizari=5)
    
    return render(request, 'lab1/detalii_carte.html', {
        'carte': carte,
        'categorii_list': categorii_list
    })


@login_required
def promotii_view(request):
    if request.method == 'POST':
        form = OfertaForm(request.POST)
        if form.is_valid():
            oferta = form.save()
            
            min_vizualizari = 2  
            rezultat = trimite_emailuri_oferta(oferta, min_vizualizari)
            
            if rezultat['total_trimise'] > 0:
                messages.success(
                    request, 
                    f'Oferta "{oferta.nume}" a fost creată! '
                    f'Au fost trimise {rezultat["total_trimise"]} emailuri către '
                    f'{len(set(r["user"].id for r in rezultat["useri_notificati"]))} utilizatori.'
                )
            else:
                messages.warning(
                    request,
                    f'Oferta "{oferta.nume}" a fost creată, dar nu au fost găsiți '
                    f'utilizatori eligibili pentru trimiterea emailurilor.'
                )
            
            return redirect('oferte')
    else:
        form = OfertaForm()
    
    oferte_list = Oferta.objects.prefetch_related('id_categorie', 'trimiteri').all().order_by('-data_incepere')[:10]
    
    return render(request, 'lab1/oferte.html', {
        'form': form,
        'oferte_list': oferte_list
    })


def trimite_emailuri_oferta(oferta, min_vizualizari=2):
    from django.conf import settings
    
    categorii_oferta = oferta.categorii.all()
    mailuri_de_trimis = []
    useri_notificati = []
    
    for categorie in categorii_oferta:
        useri_interesati = Utilizator.objects.filter(
            vizualizari__carte__id_categorie=categorie,
            email_confirmat=True
        ).annotate(
            nr_vizualizari=Count('vizualizari__id', filter=models.Q(vizualizari__carte__id_categorie=categorie))
        ).filter(
            nr_vizualizari__gte=min_vizualizari
        ).distinct()
        
        print(f"\nCategorie: {categorie.nume}")
        print(f"Utilizatori găsiți: {useri_interesati.count()}")

        template_map = {
            'Ficțiune Științifică': 'email_promotie_Ficțiune Științifică.txt',
            'Programare': 'email_promotie_Programare.txt',
        }
        
        template_name = template_map.get(
            categorie.nume, 
            'email_promotie_default.txt'
        )
        
        for user in useri_interesati:
            if TrimitereMail.objects.filter(
                oferta=oferta,
                utilizator=user,
                categorie=categorie
            ).exists():
                print(f"Utilizator {user.username} - deja trimis")
                continue

            try:
                context = {
                    'utilizator': user,
                    'subiect': oferta.subiect,
                    'mesaj': oferta.mesaj,
                    'cod_promotional': oferta.cod_promotional,
                    'reducere': oferta.reducere,
                    'data_incheiere': oferta.data_incheiere.strftime('%d.%m.%Y'),
                    'categorie_nume': categorie.nume,
                }
                
                mesaj_complet = render_to_string(
                    f'lab1/{template_name}',
                    context
                ).strip()

                linii = mesaj_complet.split('\n')
                subiect_email = linii[0].strip()
                mesaj_body = '\n'.join(linii[2:]).strip()  
                
                mailuri_de_trimis.append((
                    subiect_email,
                    mesaj_body,
                    settings.DEFAULT_FROM_EMAIL,
                    [user.email]
                ))
                
                useri_notificati.append({
                    'user': user,
                    'categorie': categorie,
                    'succes': True
                })
                
                print(f"Email pregătit pentru: {user.username} ({user.email})")
                
            except Exception as e:
                print(f"Eroare la generarea emailului pentru {user.email}: {e}")
                useri_notificati.append({
                    'user': user,
                    'categorie': categorie,
                    'succes': False
                })

    try:
        if mailuri_de_trimis:
            print(f"\n=== Trimitere {len(mailuri_de_trimis)} emailuri ===")
            send_mass_mail(mailuri_de_trimis, fail_silently=False)
            print("Emailuri trimise cu succes!")
            
            for item in useri_notificati:
                if item['succes']:
                    TrimitereMail.objects.create(
                        oferta=oferta,
                        utilizator=item['user'],
                        categorie=item['categorie'],
                        trimis_cu_succes=True
                    )
        else:
            print("Nu există emailuri de trimis")
    except Exception as e:
        print(f"Eroare la trimiterea mailurilor: {e}")
        import traceback
        traceback.print_exc()
        return {'total_trimise': 0, 'eroare': str(e), 'useri_notificati': []}
    
    return {
        'total_trimise': len(mailuri_de_trimis),
        'categorii': [c.nume for c in categorii_oferta],
        'useri_notificati': useri_notificati
    }
    
