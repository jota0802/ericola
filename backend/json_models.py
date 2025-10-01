import json
import os
from datetime import datetime, date
import random

class BancoDeDados:
    """Banco de dados super simples usando arquivo JSON"""
    
    def __init__(self, arquivo='data/meus_investimentos.json'):
        self.arquivo = arquivo
        self.dados = self.carregar_dados()
    
    def carregar_dados(self):
        """Carrega os dados do arquivo ou cria dados iniciais"""
        if os.path.exists(self.arquivo):
            try:
                with open(self.arquivo, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except:
                pass
        
        # Dados iniciais para quem está começando
        return {
            "minha_carteira": [],
            "proximo_id": 1,
            "configuracoes": {
                "inflacao_por_ano": 4.5,  # IPCA médio
                "imposto_padrao": 15.0    # IR padrão
            }
        }
    
    def salvar_dados(self):
        """Salva os dados no arquivo"""
        try:
            with open(self.arquivo, 'w', encoding='utf-8') as f:
                json.dump(self.dados, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Erro ao salvar: {e}")

class GerenciadorAtivos:
    """Classe simples para gerenciar os investimentos"""
    
    def __init__(self, banco):
        self.banco = banco
    
    def adicionar_investimento(self, nome, tipo, quantidade, preco_compra):
        """Adiciona um novo investimento à carteira"""
        novo_id = self.banco.dados["proximo_id"]
        
        novo_investimento = {
            "id": novo_id,
            "nome": nome,
            "tipo": tipo,
            "quantidade": quantidade,
            "preco_compra": preco_compra,
            "preco_atual": preco_compra,  # Começa igual ao preço de compra
            "data_compra": datetime.now().strftime('%Y-%m-%d')
        }
        
        self.banco.dados["minha_carteira"].append(novo_investimento)
        self.banco.dados["proximo_id"] += 1
        self.banco.salvar_dados()
        
        # Simular uma pequena variação no preço depois de adicionar
        self.simular_variacao_preco(novo_id)
        
        return novo_id
    
    def listar_investimentos(self):
        """Lista todos os investimentos com cálculos"""
        investimentos = []
        
        for inv in self.banco.dados["minha_carteira"]:
            valor_total = inv["quantidade"] * inv["preco_atual"]
            valor_investido = inv["quantidade"] * inv["preco_compra"]
            lucro = valor_total - valor_investido
            rentabilidade = (lucro / valor_investido * 100) if valor_investido > 0 else 0
            
            investimento_completo = {
                **inv,  # Copia todos os dados originais
                "valor_total": round(valor_total, 2),
                "valor_investido": round(valor_investido, 2),
                "rentabilidade": round(rentabilidade, 2)
            }
            investimentos.append(investimento_completo)
        
        return investimentos
    
    def remover_investimento(self, id_investimento):
        """Remove um investimento da carteira"""
        carteira = self.banco.dados["minha_carteira"]
        for i, inv in enumerate(carteira):
            if inv["id"] == id_investimento:
                carteira.pop(i)
                self.banco.salvar_dados()
                return True
        return False
    
    def simular_variacao_preco(self, id_investimento):
        """Simula uma variação aleatória no preço (para demonstração)"""
        carteira = self.banco.dados["minha_carteira"]
        for inv in carteira:
            if inv["id"] == id_investimento:
                # Variação entre -5% e +8% (mais realista)
                variacao = random.uniform(-0.05, 0.08)
                novo_preco = inv["preco_compra"] * (1 + variacao)
                inv["preco_atual"] = round(novo_preco, 2)
                self.banco.salvar_dados()
                break

class CalculadoraSimples:
    """Calculadora super simples de lucro real"""
    
    def calcular_lucro_real(self, valor_investido, valor_atual, data_compra, taxa_imposto=0.15):
        """Calcula o lucro considerando imposto e inflação"""
        
        # Calcular quantos dias se passaram
        data_compra_obj = datetime.strptime(data_compra, '%Y-%m-%d').date()
        data_hoje = date.today()
        dias = (data_hoje - data_compra_obj).days
        anos = dias / 365
        
        # Cálculos básicos
        lucro_bruto = valor_atual - valor_investido
        imposto = max(0, lucro_bruto * taxa_imposto)  # Só paga imposto se ganhou
        
        # Inflação simples (4.5% ao ano)
        inflacao_total = valor_investido * (0.045 * anos)
        lucro_real = lucro_bruto - imposto - inflacao_total
        
        return {
            "valor_investido": valor_investido,
            "valor_atual": valor_atual,
            "dias_investidos": dias,
            "lucro_bruto": round(lucro_bruto, 2),
            "imposto": round(imposto, 2),
            "perda_inflacao": round(inflacao_total, 2),
            "lucro_real": round(lucro_real, 2),
            "rentabilidade_bruta": round((lucro_bruto/valor_investido)*100, 2),
            "rentabilidade_real": round((lucro_real/valor_investido)*100, 2)
        }

# Preços fixos para demonstração (dados estáticos simples)
PRECOS_EXEMPLO = {
    # Ações populares
    "PETR4": 32.50,
    "VALE3": 68.90,
    "ITUB4": 25.80,
    "BBDC4": 13.45,
    "MGLU3": 8.90,
    
    # FIIs conhecidos
    "HGLG11": 165.20,
    "KNRI11": 89.50,
    "XPML11": 95.30,
    
    # Outros
    "BITCOIN": 180000.00,  # Em reais
    "ETHEREUM": 12000.00   # Em reais
}

def obter_preco_exemplo(nome_ativo):
    """Retorna um preço de exemplo para o ativo"""
    nome_upper = nome_ativo.upper()
    if nome_upper in PRECOS_EXEMPLO:
        # Adiciona uma pequena variação aleatória
        preco_base = PRECOS_EXEMPLO[nome_upper]
        variacao = random.uniform(-0.03, 0.03)  # ±3%
        return round(preco_base * (1 + variacao), 2)
    else:
        # Se não conhece o ativo, retorna um preço aleatório
        return round(random.uniform(10, 100), 2)