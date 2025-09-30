from flask import Flask, request, jsonify
from flask_cors import CORS
from simple_routes import api
import os
from datetime import datetime

def create_app():
    """Factory function para criar a aplicação Flask simplificada"""
    app = Flask(__name__)
    
    # Configurações básicas
    app.config['SECRET_KEY'] = 'investimentos-app-2024'
    app.config['DEBUG'] = True
    
    # Habilitar CORS para permitir requests do frontend
    CORS(app, origins=['*'])  # Permitir todas as origens em desenvolvimento
    
    # Registrar rotas da API
    app.register_blueprint(api, url_prefix='/api')
    
    # Rota raiz com informações da API
    @app.route('/')
    def index():
        return jsonify({
            'app': 'Monitor de Investimentos',
            'version': '1.0.0',
            'status': 'online',
            'database': 'JSON',
            'timestamp': datetime.now().isoformat(),
            'endpoints': {
                'health': '/api/health',
                'ativos': '/api/ativos',
                'calcular_lucro': '/api/calcular-lucro',
                'recomendacoes': '/api/recomendacoes',
                'analise_carteira': '/api/analise-carteira',
                'desempenho': '/api/desempenho',
                'precos_estaticos': '/api/precos-estaticos'
            },
            'frontend_url': 'Abrir index.html no navegador'
        })
    
    # Middleware para logging simples
    @app.before_request
    def log_request():
        print(f"📡 {request.method} {request.path}")
    
    return app

if __name__ == '__main__':
    # Criar diretório de dados se não existir
    if not os.path.exists('data'):
        os.makedirs('data')
    
    app = create_app()
    
    print("🚀 Iniciando Monitor de Investimentos")
    print("📊 Backend simplificado com JSON")
    print("🎨 Frontend com Work Sans")
    print("🌐 Servidor: http://127.0.0.1:5000")
    print("📄 Frontend: Abrir frontend/index.html no navegador")
    print("-" * 50)
    
    app.run(
        host='127.0.0.1',
        port=5000,
        debug=True,
        threaded=True
    )