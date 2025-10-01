from flask import Flask, request, jsonify
import os
from datetime import datetime

def create_app():
    """Aplicação Flask super simples para iniciantes"""
    app = Flask(__name__)
    
    # Configurações básicas
    app.config['SECRET_KEY'] = 'meu-app-investimentos'
    app.config['DEBUG'] = True
    
    # Registrar rotas da API
    from simple_routes import api
    app.register_blueprint(api, url_prefix='/api')
    
    # Página principal com informações
    @app.route('/')
    def index():
        return jsonify({
            'mensagem': '💰 Monitor de Investimentos - API Simples',
            'versao': '1.0.0',
            'status': 'funcionando',
            'data': datetime.now().strftime('%d/%m/%Y %H:%M'),
            'instrucoes': 'Abra o arquivo frontend/index.html no navegador',
            'endpoints_disponiveis': [
                'GET /api/health - Verificar se está funcionando',
                'GET /api/ativos - Ver sua carteira',
                'POST /api/ativos - Adicionar novo investimento',
                'DELETE /api/ativos/{id} - Remover investimento',
                'POST /api/calcular-lucro - Calcular lucro real'
            ]
        })
    
    return app

if __name__ == '__main__':
    # Criar pasta de dados se não existir
    if not os.path.exists('data'):
        os.makedirs('data')
        print("📁 Pasta 'data' criada para armazenar seus investimentos")
    
    app = create_app()
    
    print("=" * 50)
    print("� MONITOR DE INVESTIMENTOS INICIANDO...")
    print("=" * 50)
    print("🌐 API funcionando em: http://127.0.0.1:5000")
    print("� Frontend: Abra frontend/index.html no navegador")
    print("💡 Dica: Deixe esta janela aberta enquanto usa o app")
    print("=" * 50)
    
    app.run(
        host='127.0.0.1',
        port=5000,
        debug=True
    )