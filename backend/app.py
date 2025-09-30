from flask import Flask, request, jsonify
from flask_cors import CORS
from routes import api
import os
from datetime import datetime

def create_app():
    """Factory function para criar a aplicação Flask"""
    app = Flask(__name__)
    
    # Configurações
    app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key-change-in-production')
    app.config['DEBUG'] = os.environ.get('DEBUG', 'True').lower() == 'true'
    
    # Habilitar CORS para permitir requests do frontend
    CORS(app, origins=['http://localhost:3000', 'http://127.0.0.1:3000', 'file://'])
    
    # Registrar blueprints
    app.register_blueprint(api, url_prefix='/api')
    
    # Rota raiz
    @app.route('/')
    def index():
        return jsonify({
            'message': 'API de Monitoramento de Investimentos',
            'version': '1.0.0',
            'status': 'online',
            'timestamp': datetime.now().isoformat(),
            'endpoints': [
                '/api/health - Verificar status da API',
                '/api/ativos - Gerenciar ativos da carteira',
                '/api/calcular-lucro - Calcular lucro real',
                '/api/recomendacoes - Obter recomendações de alocação',
                '/api/analise-carteira - Analisar distribuição da carteira',
                '/api/desempenho - Obter dados de desempenho'
            ]
        })
    
    # Middleware para logging de requests
    @app.before_request
    def log_request_info():
        if app.config['DEBUG']:
            print(f"[{datetime.now()}] {request.method} {request.url}")
    
    return app

if __name__ == '__main__':
    app = create_app()
    
    # Configurações de execução
    host = os.environ.get('HOST', '127.0.0.1')
    port = int(os.environ.get('PORT', 5000))
    debug = os.environ.get('DEBUG', 'True').lower() == 'true'
    
    print(f"🚀 Iniciando API de Investimentos...")
    print(f"📊 Servidor rodando em: http://{host}:{port}")
    print(f"🔧 Modo debug: {'Ativado' if debug else 'Desativado'}")
    print(f"📝 Documentação disponível em: http://{host}:{port}")
    
    app.run(
        host=host,
        port=port,
        debug=debug,
        threaded=True
    )