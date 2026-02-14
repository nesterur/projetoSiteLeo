from app import create_app, db

app = create_app('development')

# Importar seus modelos aqui quando criá-los
# from models import Usuario, Categoria, Extrato

# Importar seus controllers (blueprints) aqui quando criá-los
# from controllers import dashboard_bp, extrato_bp, categoria_bp
# app.register_blueprint(dashboard_bp)
# app.register_blueprint(extrato_bp, url_prefix='/extratos')
# app.register_blueprint(categoria_bp, url_prefix='/categorias')

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
