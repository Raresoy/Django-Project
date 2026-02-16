from django.urls import path
from . import views
urlpatterns = [
	path("/index", views.index, name="index"),
	path("/info", views.info, name="info"),
	path("/exemplu", views.afis_template, name="exemplu"),
	path("/log", views.log, name="log"),
	path("/carti", views.lista_carti, name="lista_carti"),
	path("/carti/<uuid:id>", views.detalii_carte, name="detalii_carte"),
	path("/categorie/<str:nume_categorie>/", views.categorii, name="categorii"),
	path("/contact", views.contact, name='contact'),
	path('/register', views.register_view, name='register'),
	path('/login', views.login_view, name='login'),
	path('/logout', views.logout_view, name='logout'),
	path('/profile', views.profile_view, name='profile'),
	path('/change_password', views.change_password_view, name='change_password'),
	path('/confirma_email/<str:cod>/', views.confirma_email, name='confirma_email'),
	path('/oferte', views.promotii_view, name='promotii')
]
