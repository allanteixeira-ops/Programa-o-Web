from django.shortcuts import render, redirect, get_object_or_404
from calendarioApp.forms import TipoForms, EventoForms, NivelForms
from calendarioApp.models import Tipo, Evento, Nivel
# Create your views here.
def index(request):
    tipos = Tipo.objects.all()
    form = TipoForms()
    if request.method == 'POST':
        form = TipoForms(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save()
            obj.save()
            form = TipoForms()
    
    return render(request, 'calendario/index.html', {'form': form, 'tipos': tipos} )

def new_evento(request):
    eventos = Evento.objects.all()
    form1 = EventoForms()
    if request.method == 'POST':
        form1 = EventoForms(request.POST, request.FILES)
        if form1.is_valid():
            obj = form1.save()
            obj.save()
            form1 = EventoForms()
    
    return render(request, 'calendario/new_evento.html', {'form1': form1, "eventos":eventos} )

def editar_evento(request, id_evento):
    evento = get_object_or_404(Evento, pk=id_evento)
    form = EventoForms(instance=evento)
    eventos = Evento.objects.all()
    if(request.method == 'POST'):
        form = EventoForms(request.POST, request.FILES, instance=evento)
        if form.is_valid():
            form.save()
            return redirect('new_evento')
        else:
            return render(request, 'calendario/editar_evento.html',
                          {'form': form, 'evento': evento, 'eventos': eventos})
    else:
            return render(request, 'calendario/editar_evento.html', 
                          {'form': form, 'evento': evento, 'eventos': eventos})
            
def editar_tipo(request, id_tipo):
    tipo = get_object_or_404(Tipo, pk=id_tipo)
    form = TipoForms(instance=tipo)
    tipos = Tipo.objects.all()
    if(request.method == 'POST'):
        form = TipoForms(request.POST, request.FILES, instance=tipo)
        if form.is_valid():
            form.save()
            return redirect('index')
        else:
            return render(request, 'calendario/index.html',
                          {'form': form, 'tipo': tipo, 'tipos': tipos})
    else:
            return render(request, 'calendario/index.html', 
                          {'form': form, 'tipo': tipo, 'tipos': tipos})

def deletar_evento(request, id_evento):
    evento = get_object_or_404(Evento, pk=id_evento) 
    evento.delete()
    return redirect('index')

def deletar_tipo(request, id_tipo):
    tipo = get_object_or_404(Tipo, pk=id_tipo)
    tipo.delete()
    return redirect('index')
        
def new_nivel(request):
    nivels = Nivel.objects.all()
    form1 = NivelForms()
    if request.method == 'POST':
        form1 = NivelForms(request.POST, request.FILES)
        if form1.is_valid():
            form1.save()
            return redirect('new_nivel')

    return render(request, 'calendario/new_nivel.html', {'form1': form1, 'nivels': nivels})


def editar_nivel(request, id_nivel):
    nivel = get_object_or_404(Nivel, pk=id_nivel)
    form = NivelForms(instance=nivel)
    nivels = Nivel.objects.all()
    if(request.method == 'POST'):
        form = NivelForms(request.POST, request.FILES, instance=nivel)
        if form.is_valid():
            form.save()
            return redirect('new_nivel')
        else:
            return render(request, 'calendario/editar_nivel.html',
                          {'form': form, 'nivel': nivel, 'nivels': nivels})
    else:
            return render(request, 'calendario/editar_nivel.html', 
                          {'form': form, 'nivel': nivel, 'nivels': nivels})

def deletar_nivel(request, id_nivel):
    nivel = get_object_or_404(Nivel, pk=id_nivel)
    nivel.delete()
    return redirect('new_nivel')
