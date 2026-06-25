from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

app_name = "biblioteca"

urlpatterns = [
    #Catalago
    path("livros/", views.LivroListView.as_view(), name="livro_list"),
    path("livros/<int:pk>/", views.LivroDetailView.as_view(), name="livro_detail"),
    path("livros/novo/", views.LivroCreateView.as_view(), name="livro_create"),
    path("livros/<int:pk>/editar/", views.LivroUpdateView.as_view(), name="livro_update"),
    path("livros/<int:pk>/excluir/", views.LivroDeleteView.as_view(), name="livro_delete"),

    # emprestimo
    path("emprestimos/", views.EmprestimoListView.as_view(), name="emprestimo_list"),
    path("emprestimos/<int:pk>/", views.EmprestimoDetailView.as_view(), name="emprestimo_detail"),
    path("emprestimos/novo/", views.EmprestimoCreateView.as_view(), name="emprestimo_create"),
    path("emprestimos/<int:pk>/editar/", views.EmprestimoUpdateView.as_view(), name="emprestimo_update"),
    path("emprestimos/<int:pk>/excluir/", views.EmprestimoDeleteView.as_view(), name="emprestimo_delete"),

    # reserva
    path("reservas/", views.ReservaListView.as_view(), name="reserva_list"),
    path("reservas/<int:pk>/", views.ReservaDetailView.as_view(), name="reserva_detail"),
    path("reservas/novo/", views.ReservaCreateView.as_view(), name="reserva_create"),
    path("reservas/<int:pk>/editar/", views.ReservaUpdateView.as_view(), name="reserva_update"),
    path("reservas/<int:pk>/excluir/", views.ReservaDeleteView.as_view(), name="reserva_delete"),

    # parte de login, logout, autenticação
    path(
        "login/",
        auth_views.LoginView.as_view(template_name="registration/login.html"),
        name="login",
    ),
    path("logout/", auth_views.LogoutView.as_view(), name="logout"),
    path(
        "senha/alterar/",
        auth_views.PasswordChangeView.as_view(
            template_name="registration/password_change_form.html",
            success_url="/senha/alterada/",
        ),
        name="password_change",
    ),
    path(
        "senha/alterada/",
        auth_views.PasswordChangeDoneView.as_view(
            template_name="registration/password_change_done.html"
        ),
        name="password_change_done",
    ),
]
