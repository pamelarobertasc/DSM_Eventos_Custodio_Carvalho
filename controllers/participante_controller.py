# Ferramentas para rotas, formulários e mensagens.
from flask import (
    Blueprint,
    abort,
    flash,
    g,
    redirect,
    render_template,
    request,
    url_for,
)

# Permite tratar e-mails duplicados recusados pelo banco.
from sqlalchemy.exc import IntegrityError

from dao.participante_dao import ParticipanteDAO
from models.participante import Participante


# Agrupa as rotas de participantes.
participante_bp = Blueprint(
    "participante",
    __name__,
    url_prefix="/participantes",
)


@participante_bp.before_request
def exigir_login():
    # Reutiliza o usuário carregado pelo app.py.
    if g.usuario is None:
        return redirect(url_for("auth.login"))


def ler_campos():
    # Limpa espaços e padroniza o e-mail.
    nome = request.form.get("nome", "").strip()
    email = request.form.get("email", "").strip().lower()

    if not nome or len(nome) > 120:
        raise ValueError("Informe um nome com até 120 caracteres.")

    # Validação básica do formato do e-mail.
    if (
        len(email) > 120
        or email.count("@") != 1
        or any(caractere.isspace() for caractere in email)
    ):
        raise ValueError("Informe um e-mail válido.")

    usuario, dominio = email.split("@")

    if not usuario or not dominio or "." not in dominio:
        raise ValueError("Informe um e-mail válido.")

    return {"nome": nome, "email": email}


def mostrar_formulario(erro=None, participante=None):
    # Usa a mesma página para cadastrar, listar e editar.
    return render_template(
        "participantes.html",
        participantes=ParticipanteDAO.listar(),
        participante=participante,
        valores=request.form if request.method == "POST" else {},
        erro=erro,
    )


@participante_bp.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        try:
            campos = ler_campos()

            # Evita cadastrar novamente o mesmo e-mail.
            if ParticipanteDAO.buscar_por_email(campos["email"]):
                raise ValueError("Este e-mail já está cadastrado.")

        except ValueError as erro:
            return mostrar_formulario(erro=str(erro)), 400

        try:
            participante = Participante(**campos)
            ParticipanteDAO.salvar(participante)

        except IntegrityError:
            # O DAO já desfaz a transação quando ocorre uma falha.
            return mostrar_formulario(
                erro="Não foi possível cadastrar. Confira se o e-mail já existe."
            ), 400

        flash("Participante cadastrado!", "sucesso")
        return redirect(url_for("participante.index"), code=303)

    return mostrar_formulario()


@participante_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    participante = ParticipanteDAO.buscar_por_id(id)

    if participante is None:
        abort(404)

    if request.method == "POST":
        try:
            campos = ler_campos()
            existente = ParticipanteDAO.buscar_por_email(campos["email"])

            # Permite manter o próprio e-mail, mas não usar o de outra pessoa.
            if existente is not None and existente.id != participante.id:
                raise ValueError("Este e-mail pertence a outro participante.")

        except ValueError as erro:
            return mostrar_formulario(
                erro=str(erro),
                participante=participante,
            ), 400

        try:
            ParticipanteDAO.atualizar(participante, **campos)

        except IntegrityError:
            return mostrar_formulario(
                erro="Não foi possível atualizar. Confira se o e-mail já existe.",
                participante=participante,
            ), 400

        flash("Participante atualizado!", "sucesso")
        return redirect(url_for("participante.index"), code=303)

    return mostrar_formulario(participante=participante)


@participante_bp.post("/excluir/<int:id>")
def excluir(id):
    # Somente administradores podem excluir participantes.
    if g.usuario.perfil != "admin":
        abort(403)

    participante = ParticipanteDAO.buscar_por_id(id)

    if participante is None:
        abort(404)

    # O modelo também exclui as inscrições relacionadas.
    ParticipanteDAO.excluir(participante)

    flash("Participante e suas inscrições excluídos!", "sucesso")
    return redirect(url_for("participante.index"), code=303)