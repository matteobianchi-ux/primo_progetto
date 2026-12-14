from django.shortcuts import render
import random

def pari(request):
    voti=[]
    pari=0
    for i in range(30):
        num=random.randint(1, 20)
        voti.append(num)
        if num%2==0:
            pari+=1
            
    context={
        'voti':voti,
        'pari':pari,
    }
    return render(request, "prova_pratica_1_B/pari.html", context)
def massimo(request):
    context = {
        'var1':random.randint(1, 20),
        'var2':random.randint(1, 20),
        'var3':random.randint(1, 20)
    }
    return render(request, "prova_pratica_1_B/massimo.html", context)

def studenti(request):
    elenco_studenti={
        'studente1':True,
        'studente2':False,
        'studente3':True,
        'studente4':False,
    }
    context={
        'studenti':elenco_studenti
    }
    return render(request, "prova_pratica_1_B/studenti.html", context)

def index(request):
    voti=[]
    pari=0
    for i in range(30):
        num=random.randint(1, 20)
        voti.append(num)
        if num%2==0:
            pari+=1
            
    context={
        'voti':voti,
        'pari':pari,
    }
    return render(request, "prova_pratica_1_B/index.html", context)