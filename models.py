from app import db

class Modelo(db.Model):
    """Template para seus modelos"""
    __tablename__ = 'tabela_exemplo'
    
    id = db.Column(db.Integer, primary_key=True)
    # Adicione seus atributos aqui
    
    def __repr__(self):
        return f'<Modelo {self.id}>'
