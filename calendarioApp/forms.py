from django import forms
from calendarioApp.models import Tipo, Evento, Nivel


class TipoForms(forms.ModelForm):
    class Meta:
        model = Tipo
        fields = '__all__'


class EventoForms(forms.ModelForm):
    data_evento = forms.DateField(label='Data: ', required=False)
    nome_evento = forms.CharField(label='Evento: ')
    id_tipo = forms.ModelChoiceField(queryset=Tipo.objects.all(), label='Tipo: ')

    class Meta:
        model = Evento
        fields = ['data_evento', 'nome_evento', 'id_tipo']


class NivelForms(forms.ModelForm):
    nome_nivel = forms.CharField(label='Nivel: ')

    class Meta:
        model = Nivel
        fields = ['nome_nivel']