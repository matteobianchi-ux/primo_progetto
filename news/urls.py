from django.urls import path
from .views import home, index, ArticoloDetailView, listaArticoli, queryBase, giornalistaDetailView
app_name='news'

urlpatterns=[
    path('', home, name="homeview"),
    path('index_news', index, name='index'),
    path("articolo/<int:pk>", ArticoloDetailView, name="articolo_detail"),
    path('lista_articoli/', listaArticoli, name='lista_articoli'),
    path('lista_articoli/<int:pk>', listaArticoli, name='lista_articoli_giornalista'),
    path('giornalista_detail/<int:pk>', giornalistaDetailView, name='giornalista_detail'),
    path('query_base/', queryBase, name='query_base'),
]