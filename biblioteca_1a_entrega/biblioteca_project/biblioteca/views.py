from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.views.generic import (
    CreateView,
    DeleteView,
    DetailView,
    ListView,
    UpdateView,
)

from .forms import EmprestimoForm, LivroForm, ReservaForm
from .models import Emprestimo, Livro, Reserva


class LivroListView(LoginRequiredMixin, ListView):
    model = Livro
    template_name = "biblioteca/livro_list.html"
    context_object_name = "livros"
    paginate_by = 20


class LivroDetailView(LoginRequiredMixin, DetailView):
    model = Livro
    template_name = "biblioteca/livro_detail.html"
    context_object_name = "livro"


class LivroCreateView(LoginRequiredMixin, CreateView):
    model = Livro
    form_class = LivroForm
    template_name = "biblioteca/livro_form.html"
    success_url = reverse_lazy("biblioteca:livro_list")


class LivroUpdateView(LoginRequiredMixin, UpdateView):
    model = Livro
    form_class = LivroForm
    template_name = "biblioteca/livro_form.html"
    success_url = reverse_lazy("biblioteca:livro_list")


class LivroDeleteView(LoginRequiredMixin, DeleteView):
    model = Livro
    template_name = "biblioteca/livro_confirm_delete.html"
    success_url = reverse_lazy("biblioteca:livro_list")

class UsuarioFiltradoMixin:
    """Restringe queryset ao usuário logado, exceto para staff."""

    def get_queryset(self):
        queryset = super().get_queryset()
        if self.request.user.is_staff:
            return queryset
        return queryset.filter(usuario=self.request.user)


class EmprestimoListView(LoginRequiredMixin, UsuarioFiltradoMixin, ListView):
    model = Emprestimo
    template_name = "biblioteca/emprestimo_list.html"
    context_object_name = "emprestimos"
    paginate_by = 20


class EmprestimoDetailView(LoginRequiredMixin, UsuarioFiltradoMixin, DetailView):
    model = Emprestimo
    template_name = "biblioteca/emprestimo_detail.html"
    context_object_name = "emprestimo"


class EmprestimoCreateView(LoginRequiredMixin, CreateView):
    model = Emprestimo
    form_class = EmprestimoForm
    template_name = "biblioteca/emprestimo_form.html"
    success_url = reverse_lazy("biblioteca:emprestimo_list")

    def form_valid(self, form):
        form.instance.usuario = self.request.user
        return super().form_valid(form)


class EmprestimoUpdateView(LoginRequiredMixin, UsuarioFiltradoMixin, UpdateView):
    model = Emprestimo
    form_class = EmprestimoForm
    template_name = "biblioteca/emprestimo_form.html"
    success_url = reverse_lazy("biblioteca:emprestimo_list")


class EmprestimoDeleteView(LoginRequiredMixin, UsuarioFiltradoMixin, DeleteView):
    model = Emprestimo
    template_name = "biblioteca/emprestimo_confirm_delete.html"
    success_url = reverse_lazy("biblioteca:emprestimo_list")

class ReservaListView(LoginRequiredMixin, UsuarioFiltradoMixin, ListView):
    model = Reserva
    template_name = "biblioteca/reserva_list.html"
    context_object_name = "reservas"
    paginate_by = 20


class ReservaDetailView(LoginRequiredMixin, UsuarioFiltradoMixin, DetailView):
    model = Reserva
    template_name = "biblioteca/reserva_detail.html"
    context_object_name = "reserva"


class ReservaCreateView(LoginRequiredMixin, CreateView):
    model = Reserva
    form_class = ReservaForm
    template_name = "biblioteca/reserva_form.html"
    success_url = reverse_lazy("biblioteca:reserva_list")

    def form_valid(self, form):
        form.instance.usuario = self.request.user
        return super().form_valid(form)


class ReservaUpdateView(LoginRequiredMixin, UsuarioFiltradoMixin, UpdateView):
    model = Reserva
    form_class = ReservaForm
    template_name = "biblioteca/reserva_form.html"
    success_url = reverse_lazy("biblioteca:reserva_list")


class ReservaDeleteView(LoginRequiredMixin, UsuarioFiltradoMixin, DeleteView):
    model = Reserva
    template_name = "biblioteca/reserva_confirm_delete.html"
    success_url = reverse_lazy("biblioteca:reserva_list")
