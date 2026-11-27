# Usa a conexão compartilhada com o banco.
from extensions import db

# Importa o modelo de participante.
from models.participante import Participante


# Reúne as operações de banco dos participantes.
class ParticipanteDAO:

    @staticmethod
    def confirmar():
        # Confirma a alteração ou desfaz se houver erro.
        try:
            db.session.commit()
        except Exception:
            db.session.rollback()
            raise

    @staticmethod
    def listar():
        # Lista os participantes em ordem alfabética.
        consulta = db.select(Participante).order_by(
            Participante.nome,
            Participante.id,
        )
        return db.session.scalars(consulta).all()

    @staticmethod
    def buscar_por_id(id):
        # Retorna o participante ou None.
        return db.session.get(Participante, id)

    @staticmethod
    def buscar_por_email(email):
        # Procura um participante pelo e-mail.
        consulta = db.select(Participante).filter_by(
            email=email.strip().lower()
        )
        return db.session.scalar(consulta)

    @staticmethod
    def salvar(participante):
        # Insere um novo participante.
        db.session.add(participante)
        ParticipanteDAO.confirmar()

    @staticmethod
    def atualizar(participante, nome, email):
        # Atualiza os dados do participante encontrado.
        participante.nome = nome
        participante.email = email
        ParticipanteDAO.confirmar()

    @staticmethod
    def excluir(participante):
        # O modelo também remove as inscrições relacionadas.
        db.session.delete(participante)
        ParticipanteDAO.confirmar()