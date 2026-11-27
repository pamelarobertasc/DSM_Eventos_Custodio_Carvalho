# Usa a conexão compartilhada com o banco.
from extensions import db

# Importa o modelo de inscrição.
from models.inscricao import Inscricao


# Reúne as operações de banco das inscrições.
class InscricaoDAO:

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
        # Mostra primeiro as inscrições mais recentes.
        consulta = db.select(Inscricao).order_by(
            Inscricao.data_inscricao.desc(),
            Inscricao.id.desc(),
        )
        return db.session.scalars(consulta).all()

    @staticmethod
    def buscar_por_id(id):
        # Retorna a inscrição ou None.
        return db.session.get(Inscricao, id)

    @staticmethod
    def buscar_por_participante_evento(participante_id, evento_id):
        # Verifica se a pessoa já está inscrita naquele evento.
        consulta = db.select(Inscricao).filter_by(
            participante_id=participante_id,
            evento_id=evento_id,
        )
        return db.session.scalar(consulta)

    @staticmethod
    def contar_por_evento(evento_id):
        # Conta quantas inscrições existem no evento.
        consulta = (
            db.select(db.func.count(Inscricao.id))
            .where(Inscricao.evento_id == evento_id)
        )
        return db.session.scalar(consulta)

    @staticmethod
    def salvar(inscricao):
        # Insere uma nova inscrição.
        db.session.add(inscricao)
        InscricaoDAO.confirmar()

    @staticmethod
    def excluir(inscricao):
        # Remove a inscrição, permitindo um novo cadastro depois.
        db.session.delete(inscricao)
        InscricaoDAO.confirmar()