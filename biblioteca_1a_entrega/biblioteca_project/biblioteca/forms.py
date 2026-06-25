from django import forms

from .models import Emprestimo, Livro, Reserva


class LivroForm(forms.ModelForm):
    class Meta:
        model = Livro
        fields = [
            "titulo",
            "autor",
            "isbn",
            "categoria",
            "editora",
            "ano_publicacao",
            "quantidade_total",
            "quantidade_disponivel",
            "capa",
        ]


class EmprestimoForm(forms.ModelForm):
    class Meta:
        model = Emprestimo
        fields = ["livro", "data_devolucao_prevista", "status"]
        widgets = {
            "data_devolucao_prevista": forms.DateInput(attrs={"type": "date"}),
        }


class ReservaForm(forms.ModelForm):
    class Meta:
        model = Reserva
        fields = ["livro", "status"]
