from flask import Blueprint, request, jsonify
from models import Database, Ativo, CalculadoraLucro, RecomendacaoAlocacao
import yfinance as yf
from datetime import datetime, timedelta
import json

# Inicializar database
db = Database()
ativo_model = Ativo(db)
calculadora = CalculadoraLucro(db)

# Criar blueprint para as rotas da API
api = Blueprint('api', __name__)

@api.route('/health', methods=['GET'])
def health_check():
    """Endpoint para verificar se a API está funcionando"""
    return jsonify({
        'status': 'ok',
        'message': 'API de Investimentos está funcionando',
        'timestamp': datetime.now().isoformat()
    })

@api.route('/ativos', methods=['GET'])
def listar_ativos():
    """Lista todos os ativos da carteira"""
    try:
        usuario_id = request.args.get('usuario_id', 1, type=int)
        ativos = ativo_model.listar(usuario_id)
        
        # Calcular resumo da carteira
        valor_total = sum(ativo['valor_total'] for ativo in ativos)
        valor_investido = sum(ativo['valor_investido'] for ativo in ativos)
        lucro_total = valor_total - valor_investido
        rentabilidade_total = (lucro_total / valor_investido * 100) if valor_investido > 0 else 0
        
        resumo = {
            'valor_total': valor_total,
            'valor_investido': valor_investido,
            'lucro_total': lucro_total,
            'rentabilidade_total': rentabilidade_total,
            'quantidade_ativos': len(ativos)
        }
        
        return jsonify({
            'success': True,
            'ativos': ativos,
            'resumo': resumo
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api.route('/ativos', methods=['POST'])
def adicionar_ativo():
    """Adiciona um novo ativo à carteira"""
    try:
        dados = request.get_json()
        
        # Validar dados obrigatórios
        campos_obrigatorios = ['nome', 'tipo', 'quantidade', 'preco_compra']
        for campo in campos_obrigatorios:
            if campo not in dados:
                return jsonify({
                    'success': False,
                    'error': f'Campo obrigatório ausente: {campo}'
                }), 400
        
        usuario_id = dados.get('usuario_id', 1)
        data_compra = dados.get('data_compra')
        
        # Adicionar ativo
        ativo_id = ativo_model.adicionar(
            nome=dados['nome'],
            tipo=dados['tipo'],
            quantidade=float(dados['quantidade']),
            preco_compra=float(dados['preco_compra']),
            data_compra=data_compra,
            usuario_id=usuario_id
        )
        
        # Tentar buscar preço atual
        try:
            novo_preco = buscar_preco_yahoo(dados['nome'])
            if novo_preco:
                ativo_model.atualizar_preco(ativo_id, novo_preco)
        except:
            pass  # Se não conseguir buscar o preço, mantém o preço de compra
        
        return jsonify({
            'success': True,
            'message': 'Ativo adicionado com sucesso',
            'ativo_id': ativo_id
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api.route('/ativos/<int:ativo_id>', methods=['DELETE'])
def remover_ativo(ativo_id):
    """Remove um ativo da carteira"""
    try:
        ativo_model.remover(ativo_id)
        return jsonify({
            'success': True,
            'message': 'Ativo removido com sucesso'
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api.route('/ativos/<int:ativo_id>/preco', methods=['PUT'])
def atualizar_preco_ativo(ativo_id):
    """Atualiza o preço de um ativo específico"""
    try:
        dados = request.get_json()
        novo_preco = dados.get('preco')
        
        if not novo_preco:
            return jsonify({
                'success': False,
                'error': 'Preço não fornecido'
            }), 400
        
        ativo_model.atualizar_preco(ativo_id, float(novo_preco))
        
        return jsonify({
            'success': True,
            'message': 'Preço atualizado com sucesso'
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api.route('/ativos/atualizar-precos', methods=['POST'])
def atualizar_todos_precos():
    """Atualiza os preços de todos os ativos da carteira"""
    try:
        usuario_id = request.args.get('usuario_id', 1, type=int)
        ativos = ativo_model.listar(usuario_id)
        
        resultados = []
        
        for ativo in ativos:
            try:
                novo_preco = buscar_preco_yahoo(ativo['nome'])
                if novo_preco and novo_preco != ativo['preco_atual']:
                    ativo_model.atualizar_preco(ativo['id'], novo_preco)
                    resultados.append({
                        'ativo_id': ativo['id'],
                        'nome': ativo['nome'],
                        'preco_anterior': ativo['preco_atual'],
                        'preco_novo': novo_preco,
                        'atualizado': True
                    })
                else:
                    resultados.append({
                        'ativo_id': ativo['id'],
                        'nome': ativo['nome'],
                        'atualizado': False,
                        'motivo': 'Preço não encontrado ou sem alteração'
                    })
            except Exception as e:
                resultados.append({
                    'ativo_id': ativo['id'],
                    'nome': ativo['nome'],
                    'atualizado': False,
                    'erro': str(e)
                })
        
        return jsonify({
            'success': True,
            'message': 'Atualização de preços concluída',
            'resultados': resultados
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api.route('/calcular-lucro', methods=['POST'])
def calcular_lucro_real():
    """Calcula o lucro real de um investimento"""
    try:
        dados = request.get_json()
        
        # Validar dados obrigatórios
        campos_obrigatorios = ['valor_investido', 'valor_atual', 'data_compra']
        for campo in campos_obrigatorios:
            if campo not in dados:
                return jsonify({
                    'success': False,
                    'error': f'Campo obrigatório ausente: {campo}'
                }), 400
        
        resultado = calculadora.calcular_lucro_real(
            valor_investido=float(dados['valor_investido']),
            valor_atual=float(dados['valor_atual']),
            data_compra=dados['data_compra'],
            taxa_imposto=float(dados.get('taxa_imposto', 0.15)),
            usuario_id=dados.get('usuario_id', 1)
        )
        
        return jsonify({
            'success': True,
            'resultado': resultado
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api.route('/recomendacoes', methods=['GET'])
def obter_recomendacoes():
    """Obtém recomendações de alocação baseadas no perfil"""
    try:
        perfil = request.args.get('perfil', 'moderado')
        idade = request.args.get('idade', type=int)
        renda_mensal = request.args.get('renda_mensal', type=float)
        
        recomendacoes = RecomendacaoAlocacao.obter_recomendacoes(
            perfil_investidor=perfil,
            idade=idade,
            renda_mensal=renda_mensal
        )
        
        return jsonify({
            'success': True,
            'perfil': perfil,
            'recomendacoes': recomendacoes
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api.route('/analise-carteira', methods=['GET'])
def analisar_carteira():
    """Analisa a distribuição atual da carteira e compara com recomendações"""
    try:
        usuario_id = request.args.get('usuario_id', 1, type=int)
        perfil = request.args.get('perfil', 'moderado')
        
        # Obter ativos atuais
        ativos = ativo_model.listar(usuario_id)
        
        # Analisar distribuição atual
        distribuicao_atual = RecomendacaoAlocacao.analisar_carteira_atual(ativos)
        
        # Obter recomendações ideais
        recomendacoes_ideais = RecomendacaoAlocacao.obter_recomendacoes(perfil)
        
        # Calcular diferenças
        diferencas = {}
        for categoria in recomendacoes_ideais:
            atual = distribuicao_atual.get(categoria, 0)
            ideal = recomendacoes_ideais[categoria]
            diferencas[categoria] = ideal - atual
        
        return jsonify({
            'success': True,
            'distribuicao_atual': distribuicao_atual,
            'recomendacoes_ideais': recomendacoes_ideais,
            'diferencas': diferencas,
            'total_ativos': len(ativos)
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api.route('/desempenho', methods=['GET'])
def obter_desempenho():
    """Obtém dados de desempenho da carteira"""
    try:
        usuario_id = request.args.get('usuario_id', 1, type=int)
        tipo_filtro = request.args.get('tipo')
        periodo = request.args.get('periodo', '30d')
        
        ativos = ativo_model.listar(usuario_id)
        
        # Filtrar por tipo se especificado
        if tipo_filtro and tipo_filtro != 'todos':
            ativos = [a for a in ativos if tipo_filtro.lower() in a['tipo'].lower()]
        
        # Calcular métricas de desempenho
        if not ativos:
            return jsonify({
                'success': True,
                'desempenho': {
                    'valor_total': 0,
                    'rentabilidade_media': 0,
                    'melhor_ativo': None,
                    'pior_ativo': None,
                    'total_ativos': 0
                }
            })
        
        rentabilidades = [a['rentabilidade'] for a in ativos]
        melhor_ativo = max(ativos, key=lambda x: x['rentabilidade'])
        pior_ativo = min(ativos, key=lambda x: x['rentabilidade'])
        
        desempenho = {
            'valor_total': sum(a['valor_total'] for a in ativos),
            'valor_investido': sum(a['valor_investido'] for a in ativos),
            'rentabilidade_media': sum(rentabilidades) / len(rentabilidades),
            'melhor_ativo': {
                'nome': melhor_ativo['nome'],
                'rentabilidade': melhor_ativo['rentabilidade']
            },
            'pior_ativo': {
                'nome': pior_ativo['nome'],
                'rentabilidade': pior_ativo['rentabilidade']
            },
            'total_ativos': len(ativos),
            'ativos_positivos': len([a for a in ativos if a['rentabilidade'] > 0]),
            'ativos_negativos': len([a for a in ativos if a['rentabilidade'] < 0])
        }
        
        return jsonify({
            'success': True,
            'desempenho': desempenho,
            'filtros': {
                'tipo': tipo_filtro,
                'periodo': periodo
            }
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

def buscar_preco_yahoo(simbolo):
    """Busca o preço atual de um ativo no Yahoo Finance"""
    try:
        # Tentar diferentes variações do símbolo
        simbolos_teste = [
            simbolo,
            f"{simbolo}.SA",  # Para ações brasileiras
            f"{simbolo}11.SA",  # Para FIIs
        ]
        
        for simbolo_teste in simbolos_teste:
            try:
                ticker = yf.Ticker(simbolo_teste)
                info = ticker.history(period="1d")
                
                if not info.empty:
                    return float(info['Close'].iloc[-1])
            except:
                continue
        
        return None
        
    except Exception:
        return None

# Tratamento de erros global
@api.errorhandler(404)
def not_found(error):
    return jsonify({
        'success': False,
        'error': 'Endpoint não encontrado'
    }), 404

@api.errorhandler(500)
def internal_error(error):
    return jsonify({
        'success': False,
        'error': 'Erro interno do servidor'
    }), 500