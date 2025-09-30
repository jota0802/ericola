from flask import Blueprint, request, jsonify
from json_models import (
    JSONDatabase, AtivoService, CalculadoraLucroService, 
    RecomendacaoService, PrecosService
)
from datetime import datetime
import random

# Inicializar serviços
db = JSONDatabase()
ativo_service = AtivoService(db)
calculadora_service = CalculadoraLucroService(db)

# Criar blueprint para as rotas da API
api = Blueprint('api', __name__)

@api.route('/health', methods=['GET'])
def health_check():
    """Endpoint para verificar se a API está funcionando"""
    return jsonify({
        'status': 'ok',
        'message': 'API de Investimentos está funcionando',
        'timestamp': datetime.now().isoformat(),
        'database': 'JSON',
        'total_ativos': len([a for a in db.data["ativos"] if a["ativo"]])
    })

@api.route('/ativos', methods=['GET'])
def listar_ativos():
    """Lista todos os ativos da carteira"""
    try:
        usuario_id = request.args.get('usuario_id', 1, type=int)
        ativos = ativo_service.listar(usuario_id)
        
        # Calcular resumo da carteira
        valor_total = sum(ativo['valor_total'] for ativo in ativos)
        valor_investido = sum(ativo['valor_investido'] for ativo in ativos)
        lucro_total = valor_total - valor_investido
        rentabilidade_total = (lucro_total / valor_investido * 100) if valor_investido > 0 else 0
        
        resumo = {
            'valor_total': round(valor_total, 2),
            'valor_investido': round(valor_investido, 2),
            'lucro_total': round(lucro_total, 2),
            'rentabilidade_total': round(rentabilidade_total, 2),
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
        ativo_id = ativo_service.adicionar(
            nome=dados['nome'],
            tipo=dados['tipo'],
            quantidade=float(dados['quantidade']),
            preco_compra=float(dados['preco_compra']),
            data_compra=data_compra,
            usuario_id=usuario_id
        )
        
        # Simular atualização de preço após alguns segundos
        novo_preco = simular_preco_ativo(dados['nome'], float(dados['preco_compra']))
        if novo_preco != float(dados['preco_compra']):
            ativo_service.atualizar_preco(ativo_id, novo_preco)
        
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
        if ativo_service.remover(ativo_id):
            return jsonify({
                'success': True,
                'message': 'Ativo removido com sucesso'
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Ativo não encontrado'
            }), 404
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
        
        if ativo_service.atualizar_preco(ativo_id, float(novo_preco)):
            return jsonify({
                'success': True,
                'message': 'Preço atualizado com sucesso'
            })
        else:
            return jsonify({
                'success': False,
                'error': 'Ativo não encontrado'
            }), 404
        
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
        ativos = ativo_service.listar(usuario_id)
        
        resultados = []
        precos_estaticos = PrecosService.obter_precos_estaticos()
        
        for ativo in ativos:
            try:
                # Tentar obter preço estático primeiro
                nome_upper = ativo['nome'].upper()
                novo_preco = None
                
                if nome_upper in precos_estaticos:
                    novo_preco = precos_estaticos[nome_upper]
                else:
                    # Simular variação de preço
                    novo_preco = PrecosService.simular_variacao_preco(
                        ativo['preco_atual'], 
                        volatilidade=0.1
                    )
                
                if novo_preco and abs(novo_preco - ativo['preco_atual']) > 0.01:
                    ativo_service.atualizar_preco(ativo['id'], novo_preco)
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
                        'motivo': 'Sem alteração significativa'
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
        
        resultado = calculadora_service.calcular_lucro_real(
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
        
        recomendacoes = RecomendacaoService.obter_recomendacoes(
            perfil_investidor=perfil,
            idade=idade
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
        ativos = ativo_service.listar(usuario_id)
        
        # Analisar distribuição atual
        distribuicao_atual = RecomendacaoService.analisar_carteira_atual(ativos)
        
        # Obter recomendações ideais
        recomendacoes_ideais = RecomendacaoService.obter_recomendacoes(perfil)
        
        # Calcular diferenças
        diferencas = {}
        for categoria in recomendacoes_ideais:
            atual = distribuicao_atual.get(categoria, 0)
            ideal = recomendacoes_ideais[categoria]
            diferencas[categoria] = round(ideal - atual, 1)
        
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
        
        ativos = ativo_service.listar(usuario_id)
        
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
            'valor_total': round(sum(a['valor_total'] for a in ativos), 2),
            'valor_investido': round(sum(a['valor_investido'] for a in ativos), 2),
            'rentabilidade_media': round(sum(rentabilidades) / len(rentabilidades), 2),
            'melhor_ativo': {
                'nome': melhor_ativo['nome'],
                'rentabilidade': round(melhor_ativo['rentabilidade'], 2)
            },
            'pior_ativo': {
                'nome': pior_ativo['nome'],
                'rentabilidade': round(pior_ativo['rentabilidade'], 2)
            },
            'total_ativos': len(ativos),
            'ativos_positivos': len([a for a in ativos if a['rentabilidade'] > 0]),
            'ativos_negativos': len([a for a in ativos if a['rentabilidade'] < 0])
        }
        
        return jsonify({
            'success': True,
            'desempenho': desempenho
        })
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

@api.route('/precos-estaticos', methods=['GET'])
def obter_precos_estaticos():
    """Retorna lista de preços estáticos disponíveis"""
    try:
        precos = PrecosService.obter_precos_estaticos()
        return jsonify({
            'success': True,
            'precos': precos,
            'total': len(precos)
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

def simular_preco_ativo(nome: str, preco_base: float) -> float:
    """Simula um novo preço para um ativo"""
    precos_estaticos = PrecosService.obter_precos_estaticos()
    nome_upper = nome.upper()
    
    if nome_upper in precos_estaticos:
        # Adicionar pequena variação ao preço estático
        preco_estatico = precos_estaticos[nome_upper]
        variacao = random.uniform(-0.05, 0.05)  # ±5%
        return round(preco_estatico * (1 + variacao), 2)
    else:
        # Simular variação baseada no preço base
        return PrecosService.simular_variacao_preco(preco_base, 0.1)

# Tratamento de erros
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