from flask import Blueprint, request, jsonify
from json_models import BancoDeDados, GerenciadorAtivos, CalculadoraSimples
from datetime import datetime

# Criar instâncias das classes
banco = BancoDeDados()
gerenciador = GerenciadorAtivos(banco)
calculadora = CalculadoraSimples()

# Criar blueprint para as rotas
api = Blueprint('api', __name__)

@api.route('/health', methods=['GET'])
def verificar_saude():
    """Verifica se a API está funcionando"""
    return jsonify({
        'status': 'funcionando',
        'mensagem': 'API do Monitor de Investimentos está OK!',
        'data_hora': datetime.now().strftime('%d/%m/%Y %H:%M:%S'),
        'total_investimentos': len(banco.dados["minha_carteira"])
    })

@api.route('/ativos', methods=['GET'])
def listar_meus_ativos():
    """Lista todos os meus investimentos"""
    try:
        investimentos = gerenciador.listar_investimentos()
        
        # Calcular totais da carteira
        valor_total_carteira = sum(inv['valor_total'] for inv in investimentos)
        valor_investido_total = sum(inv['valor_investido'] for inv in investimentos)
        lucro_total = valor_total_carteira - valor_investido_total
        
        resumo_carteira = {
            'valor_total': round(valor_total_carteira, 2),
            'valor_investido': round(valor_investido_total, 2),
            'lucro_total': round(lucro_total, 2),
            'rentabilidade_geral': round((lucro_total / valor_investido_total * 100), 2) if valor_investido_total > 0 else 0,
            'quantidade_investimentos': len(investimentos)
        }
        
        return jsonify({
            'sucesso': True,
            'investimentos': investimentos,
            'resumo': resumo_carteira
        })
        
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': f'Erro ao buscar investimentos: {str(e)}'
        }), 500

@api.route('/ativos', methods=['POST'])
def adicionar_novo_ativo():
    """Adiciona um novo investimento"""
    try:
        dados = request.get_json()
        
        # Verificar se tem todos os dados necessários
        if not dados.get('nome'):
            return jsonify({'sucesso': False, 'erro': 'Nome do ativo é obrigatório'}), 400
        if not dados.get('tipo'):
            return jsonify({'sucesso': False, 'erro': 'Tipo do ativo é obrigatório'}), 400
        if not dados.get('quantidade'):
            return jsonify({'sucesso': False, 'erro': 'Quantidade é obrigatória'}), 400
        if not dados.get('preco_compra'):
            return jsonify({'sucesso': False, 'erro': 'Preço de compra é obrigatório'}), 400
        
        # Adicionar o investimento
        novo_id = gerenciador.adicionar_investimento(
            nome=dados['nome'],
            tipo=dados['tipo'],
            quantidade=float(dados['quantidade']),
            preco_compra=float(dados['preco_compra'])
        )
        
        return jsonify({
            'sucesso': True,
            'mensagem': f'Investimento {dados["nome"]} adicionado com sucesso!',
            'id': novo_id
        })
        
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': f'Erro ao adicionar investimento: {str(e)}'
        }), 500

@api.route('/ativos/<int:id_ativo>', methods=['DELETE'])
def remover_ativo(id_ativo):
    """Remove um investimento da carteira"""
    try:
        sucesso = gerenciador.remover_investimento(id_ativo)
        
        if sucesso:
            return jsonify({
                'sucesso': True,
                'mensagem': 'Investimento removido com sucesso!'
            })
        else:
            return jsonify({
                'sucesso': False,
                'erro': 'Investimento não encontrado'
            }), 404
            
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': f'Erro ao remover investimento: {str(e)}'
        }), 500

@api.route('/calcular-lucro', methods=['POST'])
def calcular_meu_lucro():
    """Calcula o lucro real de um investimento"""
    try:
        dados = request.get_json()
        
        # Verificar dados obrigatórios
        if not dados.get('valor_investido'):
            return jsonify({'sucesso': False, 'erro': 'Valor investido é obrigatório'}), 400
        if not dados.get('valor_atual'):
            return jsonify({'sucesso': False, 'erro': 'Valor atual é obrigatório'}), 400
        if not dados.get('data_compra'):
            return jsonify({'sucesso': False, 'erro': 'Data de compra é obrigatória'}), 400
        
        # Fazer o cálculo
        resultado = calculadora.calcular_lucro_real(
            valor_investido=float(dados['valor_investido']),
            valor_atual=float(dados['valor_atual']),
            data_compra=dados['data_compra'],
            taxa_imposto=float(dados.get('taxa_imposto', 0.15))
        )
        
        return jsonify({
            'sucesso': True,
            'calculo': resultado
        })
        
    except Exception as e:
        return jsonify({
            'sucesso': False,
            'erro': f'Erro no cálculo: {str(e)}'
        }), 500

@api.route('/recomendacoes', methods=['GET'])
def obter_minhas_recomendacoes():
    """Retorna recomendações simples baseadas no perfil"""
    perfil = request.args.get('perfil', 'moderado')
    
    # Recomendações bem simples
    recomendacoes_por_perfil = {
        'conservador': [
            {'categoria': 'Renda Fixa', 'descricao': 'CDB, Tesouro Direto, Poupança', 'porcentagem': 70},
            {'categoria': 'Fundos Imobiliários', 'descricao': 'FIIs para renda mensal', 'porcentagem': 20},
            {'categoria': 'Ações', 'descricao': 'Ações de empresas sólidas', 'porcentagem': 10}
        ],
        'moderado': [
            {'categoria': 'Renda Fixa', 'descricao': 'Base segura da carteira', 'porcentagem': 50},
            {'categoria': 'Ações', 'descricao': 'Crescimento a longo prazo', 'porcentagem': 30},
            {'categoria': 'FIIs', 'descricao': 'Renda passiva mensal', 'porcentagem': 15},
            {'categoria': 'Outros', 'descricao': 'ETFs, criptos (pouco)', 'porcentagem': 5}
        ],
        'arrojado': [
            {'categoria': 'Ações', 'descricao': 'Foco em crescimento', 'porcentagem': 50},
            {'categoria': 'Renda Fixa', 'descricao': 'Reserva de emergência', 'porcentagem': 25},
            {'categoria': 'Investimentos Alternativos', 'descricao': 'Criptos, REITs, ETFs', 'porcentagem': 15},
            {'categoria': 'FIIs', 'descricao': 'Diversificação', 'porcentagem': 10}
        ]
    }
    
    recomendacoes = recomendacoes_por_perfil.get(perfil, recomendacoes_por_perfil['moderado'])
    
    return jsonify({
        'sucesso': True,
        'perfil_escolhido': perfil,
        'recomendacoes': recomendacoes,
        'dica': 'Essas são sugestões gerais. Sempre estude antes de investir!'
    })

# Tratamento de erros simples
@api.errorhandler(404)
def nao_encontrado(erro):
    return jsonify({
        'sucesso': False,
        'erro': 'Página não encontrada'
    }), 404

@api.errorhandler(500)
def erro_interno(erro):
    return jsonify({
        'sucesso': False,
        'erro': 'Erro interno do servidor'
    }), 500