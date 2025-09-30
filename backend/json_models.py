import json
import os
from datetime import datetime, date
from typing import List, Dict, Any

class JSONDatabase:
    def __init__(self, data_file='data/investimentos.json'):
        self.data_file = data_file
        self.data_dir = os.path.dirname(data_file)
        
        # Criar diretório se não existir
        if self.data_dir and not os.path.exists(self.data_dir):
            os.makedirs(self.data_dir)
        
        self.data = self.load_data()
    
    def load_data(self) -> Dict[str, Any]:
        """Carrega dados do arquivo JSON ou cria estrutura inicial"""
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, FileNotFoundError):
                pass
        
        # Estrutura inicial padrão
        return {
            "usuarios": [
                {
                    "id": 1,
                    "nome": "Usuário Principal",
                    "email": "usuario@exemplo.com",
                    "perfil_investidor": "moderado",
                    "data_criacao": datetime.now().isoformat()
                }
            ],
            "ativos": [],
            "historico_precos": [],
            "calculos_lucro": [],
            "configuracoes": {
                "inflacao_anual": 4.5,
                "taxa_imposto_padrao": 15.0,
                "moeda": "BRL"
            },
            "contador_ids": {
                "ativos": 1,
                "usuarios": 2,
                "calculos": 1
            }
        }
    
    def save_data(self):
        """Salva dados no arquivo JSON"""
        try:
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(self.data, f, indent=2, ensure_ascii=False, default=str)
        except Exception as e:
            print(f"Erro ao salvar dados: {e}")
    
    def get_next_id(self, entity: str) -> int:
        """Obtém o próximo ID para uma entidade"""
        current_id = self.data["contador_ids"][entity]
        self.data["contador_ids"][entity] += 1
        return current_id

class AtivoService:
    def __init__(self, db: JSONDatabase):
        self.db = db
    
    def adicionar(self, nome: str, tipo: str, quantidade: float, preco_compra: float, 
                 data_compra: str = None, usuario_id: int = 1) -> int:
        """Adiciona um novo ativo"""
        if data_compra is None:
            data_compra = datetime.now().strftime('%Y-%m-%d')
        
        ativo_id = self.db.get_next_id('ativos')
        
        novo_ativo = {
            "id": ativo_id,
            "usuario_id": usuario_id,
            "nome": nome,
            "tipo": tipo,
            "quantidade": quantidade,
            "preco_compra": preco_compra,
            "preco_atual": preco_compra,
            "data_compra": data_compra,
            "data_atualizacao": datetime.now().isoformat(),
            "ativo": True
        }
        
        self.db.data["ativos"].append(novo_ativo)
        
        # Adicionar ao histórico de preços
        self.db.data["historico_precos"].append({
            "ativo_id": ativo_id,
            "preco": preco_compra,
            "data_registro": datetime.now().isoformat()
        })
        
        self.db.save_data()
        return ativo_id
    
    def listar(self, usuario_id: int = 1) -> List[Dict[str, Any]]:
        """Lista todos os ativos ativos de um usuário"""
        ativos = [
            ativo for ativo in self.db.data["ativos"]
            if ativo["usuario_id"] == usuario_id and ativo["ativo"]
        ]
        
        # Calcular métricas para cada ativo
        for ativo in ativos:
            valor_total = ativo["quantidade"] * ativo["preco_atual"]
            valor_investido = ativo["quantidade"] * ativo["preco_compra"]
            
            ativo["valor_total"] = valor_total
            ativo["valor_investido"] = valor_investido
            ativo["rentabilidade"] = ((valor_total - valor_investido) / valor_investido * 100) if valor_investido > 0 else 0
        
        return sorted(ativos, key=lambda x: x["data_compra"], reverse=True)
    
    def atualizar_preco(self, ativo_id: int, novo_preco: float):
        """Atualiza o preço atual de um ativo"""
        for ativo in self.db.data["ativos"]:
            if ativo["id"] == ativo_id:
                ativo["preco_atual"] = novo_preco
                ativo["data_atualizacao"] = datetime.now().isoformat()
                
                # Adicionar ao histórico
                self.db.data["historico_precos"].append({
                    "ativo_id": ativo_id,
                    "preco": novo_preco,
                    "data_registro": datetime.now().isoformat()
                })
                
                self.db.save_data()
                return True
        return False
    
    def remover(self, ativo_id: int):
        """Remove um ativo (soft delete)"""
        for ativo in self.db.data["ativos"]:
            if ativo["id"] == ativo_id:
                ativo["ativo"] = False
                ativo["data_atualizacao"] = datetime.now().isoformat()
                self.db.save_data()
                return True
        return False
    
    def obter_por_id(self, ativo_id: int) -> Dict[str, Any] | None:
        """Obtém um ativo específico pelo ID"""
        for ativo in self.db.data["ativos"]:
            if ativo["id"] == ativo_id and ativo["ativo"]:
                return ativo
        return None

class CalculadoraLucroService:
    def __init__(self, db: JSONDatabase):
        self.db = db
    
    def calcular_lucro_real(self, valor_investido: float, valor_atual: float, 
                          data_compra: str, taxa_imposto: float = 0.15, 
                          usuario_id: int = 1) -> Dict[str, Any]:
        """Calcula o lucro real considerando impostos e inflação"""
        
        # Converter data de compra
        if isinstance(data_compra, str):
            data_compra_obj = datetime.strptime(data_compra, '%Y-%m-%d').date()
        else:
            data_compra_obj = data_compra
        
        data_atual = date.today()
        dias_investidos = (data_atual - data_compra_obj).days
        anos_investidos = dias_investidos / 365.25
        
        # Calcular lucro bruto
        lucro_bruto = valor_atual - valor_investido
        rentabilidade_bruta = (lucro_bruto / valor_investido) * 100 if valor_investido > 0 else 0
        
        # Calcular imposto sobre o lucro
        imposto = max(0, lucro_bruto * taxa_imposto)
        
        # Calcular correção pela inflação
        inflacao_anual = self.db.data["configuracoes"]["inflacao_anual"] / 100
        valor_corrigido_inflacao = valor_investido * (1 + inflacao_anual) ** anos_investidos
        perda_inflacao = valor_corrigido_inflacao - valor_investido
        
        # Lucro real
        lucro_liquido = lucro_bruto - imposto
        lucro_real = lucro_liquido - perda_inflacao
        rentabilidade_real = (lucro_real / valor_investido) * 100 if valor_investido > 0 else 0
        
        resultado = {
            "valor_investido": valor_investido,
            "valor_atual": valor_atual,
            "dias_investidos": dias_investidos,
            "anos_investidos": round(anos_investidos, 2),
            "lucro_bruto": lucro_bruto,
            "rentabilidade_bruta": rentabilidade_bruta,
            "imposto": imposto,
            "taxa_imposto": taxa_imposto,
            "perda_inflacao": perda_inflacao,
            "lucro_liquido": lucro_liquido,
            "lucro_real": lucro_real,
            "rentabilidade_real": rentabilidade_real
        }
        
        # Salvar cálculo
        self.salvar_calculo(resultado, data_compra, usuario_id)
        
        return resultado
    
    def salvar_calculo(self, resultado: Dict[str, Any], data_compra: str, usuario_id: int = 1):
        """Salva o cálculo no histórico"""
        calculo_id = self.db.get_next_id('calculos')
        
        calculo = {
            "id": calculo_id,
            "usuario_id": usuario_id,
            "valor_investido": resultado["valor_investido"],
            "valor_atual": resultado["valor_atual"],
            "data_compra": data_compra,
            "taxa_imposto": resultado["taxa_imposto"],
            "lucro_bruto": resultado["lucro_bruto"],
            "lucro_real": resultado["lucro_real"],
            "data_calculo": datetime.now().isoformat()
        }
        
        self.db.data["calculos_lucro"].append(calculo)
        self.db.save_data()

class RecomendacaoService:
    @staticmethod
    def obter_recomendacoes(perfil_investidor: str, idade: int = None) -> Dict[str, float]:
        """Retorna recomendações de alocação baseadas no perfil"""
        
        # Recomendações base (valores estáticos)
        recomendacoes_base = {
            'conservador': {
                'renda_fixa': 70.0,
                'fiis': 20.0,
                'acoes': 10.0,
                'alternativo': 0.0
            },
            'moderado': {
                'renda_fixa': 50.0,
                'acoes': 30.0,
                'fiis': 15.0,
                'alternativo': 5.0
            },
            'arrojado': {
                'acoes': 50.0,
                'renda_fixa': 25.0,
                'alternativo': 15.0,
                'fiis': 10.0
            }
        }
        
        recomendacao = recomendacoes_base.get(perfil_investidor, recomendacoes_base['moderado'])
        
        # Ajustar baseado na idade (se fornecida)
        if idade:
            if idade < 30 and perfil_investidor != 'arrojado':
                # Jovens podem ser mais agressivos
                recomendacao['acoes'] += 10
                recomendacao['renda_fixa'] -= 10
            elif idade > 50 and perfil_investidor != 'conservador':
                # Mais conservador com a idade
                recomendacao['renda_fixa'] += 15
                recomendacao['acoes'] -= 10
                recomendacao['alternativo'] = max(0, recomendacao['alternativo'] - 5)
        
        # Normalizar para 100%
        total = sum(recomendacao.values())
        for categoria in recomendacao:
            recomendacao[categoria] = round((recomendacao[categoria] / total) * 100, 1)
        
        return recomendacao
    
    @staticmethod
    def analisar_carteira_atual(ativos: List[Dict[str, Any]]) -> Dict[str, float]:
        """Analisa a distribuição atual da carteira"""
        if not ativos:
            return {}
        
        total_valor = sum(ativo['valor_total'] for ativo in ativos)
        
        distribuicao = {
            'renda_fixa': 0.0,
            'acoes': 0.0,
            'fiis': 0.0,
            'alternativo': 0.0
        }
        
        for ativo in ativos:
            tipo_lower = ativo['tipo'].lower()
            valor_percentual = (ativo['valor_total'] / total_valor) * 100
            
            if any(palavra in tipo_lower for palavra in ['cdb', 'lci', 'lca', 'tesouro', 'renda fixa']):
                distribuicao['renda_fixa'] += valor_percentual
            elif any(palavra in tipo_lower for palavra in ['acao', 'açao', 'ações']):
                distribuicao['acoes'] += valor_percentual
            elif any(palavra in tipo_lower for palavra in ['fii', 'imobiliario', 'imobiliário']):
                distribuicao['fiis'] += valor_percentual
            else:
                distribuicao['alternativo'] += valor_percentual
        
        return {k: round(v, 1) for k, v in distribuicao.items()}

class PrecosService:
    """Serviço para simular preços de ativos (versão estática)"""
    
    @staticmethod
    def simular_variacao_preco(preco_base: float, volatilidade: float = 0.15) -> float:
        """Simula uma variação de preço baseada na volatilidade"""
        import random
        
        # Gerar variação entre -volatilidade e +volatilidade
        variacao = random.uniform(-volatilidade, volatilidade)
        novo_preco = preco_base * (1 + variacao)
        
        return round(novo_preco, 2)
    
    @staticmethod
    def obter_precos_estaticos() -> Dict[str, float]:
        """Retorna preços estáticos para alguns ativos comuns"""
        return {
            # Ações
            "PETR4": 32.50,
            "VALE3": 68.90,
            "ITUB4": 25.80,
            "BBDC4": 13.45,
            "ABEV3": 12.75,
            "B3SA3": 10.20,
            "WEGE3": 42.30,
            "MGLU3": 8.90,
            "SUZB3": 45.60,
            "RENT3": 52.80,
            
            # FIIs
            "HGLG11": 165.20,
            "KNRI11": 89.50,
            "XPML11": 95.30,
            "BCFF11": 78.90,
            "MXRF11": 9.85,
            "VISC11": 98.70,
            "KNCR11": 96.40,
            "HGBS11": 145.60,
            
            # Criptomoedas (em USD simulado)
            "BTC": 45000.00,
            "ETH": 3200.00,
            "ADA": 0.85,
            "DOT": 8.90,
            
            # Renda Fixa (rendimento anual %)
            "SELIC": 12.75,
            "CDI": 12.50,
            "IPCA": 4.50
        }