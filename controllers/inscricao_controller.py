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

# Permite tratar inscrições duplicadas recusadas pelo banco.
from sqlalchemy.exc import IntegrityError

from dao.evento_dao import EventoDAO
from dao.participante_dao import ParticipanteDAO
from dao.inscricao_dao import InscricaoDAO
from models.inscricao import Inscricao


# Agrupa as rotas de inscrições.
inscricao_bp = Blueprint(
    "inscricao",
    __name__,
    url_prefix="/inscricoes",
)


@inscricao_bp.before_request
def exigir_login():
    # Reutiliza o usuário carregado pelo app.py.
    if g.usuario is None:
        return redirect(url_for("auth.login"))


def mostrar_formulario(erro=None):
    # Entrega as listas necessárias para montar a página.
    return render_template(
        "inscricoes.html",
        inscricoes=InscricaoDAO.listar(),
        participantes=ParticipanteDAO.listar(),
        eventos=EventoDAO.listar(),
        valores=request.form if request.method == "POST" else {},
        erro=erro,
    )


@inscricao_bp.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        try:
            # Os IDs chegam como texto pelo formulário.
            participante_id = int(
                request.form.get("participante_id", "")
            )
            evento_id = int(
                request.form.get("evento_id", "")
            )

        except ValueError:
            return mostrar_formulario(
                erro="Selecione um participante e um evento."
            ), 400

        # Confere se os registros escolhidos existem.
        participante = ParticipanteDAO.buscar_por_id(participante_id)
        evento = EventoDAO.buscar_por_id(evento_id)

        if participante is None or evento is None:
            return mostrar_formulario(
                erro="Participante ou evento não encontrado."
            ), 400

        # Impede a mesma pessoa de se inscrever duas vezes no evento.
        existente = InscricaoDAO.buscar_por_participante_evento(
            participante_id,
            evento_id,
        )

        if existente is not None:
            return mostrar_formulario(
                erro="Este participante já está inscrito neste evento."
            ), 400

        # Confere a capacidade antes de cadastrar a inscrição.
        # None significa que o evento não possui limite de vagas.
        if evento.vagas is not None:
            total_inscritos = InscricaoDAO.contar_por_evento(evento.id)

            if total_inscritos >= evento.vagas:
                return mostrar_formulario(
                    erro="Este evento não possui vagas disponíveis."
                ), 400

        try:
            inscricao = Inscricao(
                participante_id=participante_id,
                evento_id=evento_id,
            )
            InscricaoDAO.salvar(inscricao)

        except IntegrityError:
            # O DAO já desfaz a transação quando ocorre uma falha.
            return mostrar_formulario(
                erro=(
                    "Não foi possível realizar a inscrição. "
                    "Confira se ela já existe e se os registros "
                    "ainda estão disponíveis."
                )
            ), 400

        flash("Inscrição realizada!", "sucesso")
        return redirect(url_for("inscricao.index"), code=303)

    return mostrar_formulario()


@inscricao_bp.post("/cancelar/<int:id>")
def cancelar(id):
    # Somente administradores podem cancelar inscrições.
    if g.usuario.perfil != "admin":
        abort(403)

    inscricao = InscricaoDAO.buscar_por_id(id)

    if inscricao is None:
        abort(404)

    InscricaoDAO.excluir(inscricao)

    flash("Inscrição cancelada!", "sucesso")
    return redirect(url_for("inscricao.index"), code=303)