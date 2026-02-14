# 🎯 Organizador Financeiro - Base MVC

Estrutura minimalista para você criar seus próprios modelos, views e controllers.

## 📂 Estrutura

```
├── app.py              ← Factory function (não mexa)
├── config.py           ← Configurações (não mexa)
├── run.py              ← Inicie aqui: python run.py
├── models.py           ← CRIE seus modelos aqui
├── controllers.py      ← CRIE seus controllers aqui
├── templates/          ← HTML (Jinja2)
├── static/
│   ├── css/
│   └── js/
└── requirements.txt
```

## 🚀 Como Usar

### 1. Criar Modelo
Edite `models.py`:
```python
from app import db

class Usuario(db.Model):
    __tablename__ = 'usuarios'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)

class Categoria(db.Model):
    __tablename__ = 'categorias'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(50), unique=True)
```

### 2. Registrar Modelos em run.py
```python
from models import Usuario, Categoria
```

### 3. Criar Controller
Edite `controllers.py`:
```python
from flask import Blueprint, render_template

dashboard_bp = Blueprint('dashboard', __name__)

@dashboard_bp.route('/')
def index():
    return render_template('index.html')
```

### 4. Registrar Controller em run.py
```python
from controllers import dashboard_bp
app.register_blueprint(dashboard_bp)
```

### 5. Criar Template
Crie `templates/index.html`:
```html
<!DOCTYPE html>
<html>
<head>
    <title>Organizador</title>
</head>
<body>
    <h1>Bem-vindo!</h1>
</body>
</html>
```

## ▶️ Executar
```powershell
python run.py
```

Acesse: http://localhost:5000

---
**Pronto para criar!** 🚀
