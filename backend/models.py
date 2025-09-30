import sqlite3
from datetime import datetime
import json

class Database:
    def __init__(self, db_path='investimentos.db'):
        self.db_path = db_path
        self.init_database()
    
    def init_database(self):
        """Inicializa o banco de dados com as tabelas necessárias"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Tabela de usuários (para futuras expansões)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS usuarios (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nome TEXT NOT NULL,
                email TEXT UNIQUE,
                perfil_investidor TEXT DEFAULT 'moderado',
                data_criacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        # Tabela de ativos
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS ativos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id INTEGER DEFAULT 1,
                nome TEXT NOT NULL,
                tipo TEXT NOT NULL,
                quantidade REAL NOT NULL,
                preco_compra REAL NOT NULL,
                preco_atual REAL NOT NULL,
                data_compra DATE NOT NULL,
                data_atualizacao TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                ativo BOOLEAN DEFAULT 1,
                FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
            )
        ''')
        
        # Tabela de histórico de preços
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS historico_precos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                ativo_id INTEGER NOT NULL,
                preco REAL NOT NULL,
                data_registro TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (ativo_id) REFERENCES ativos (id)
            )
        ''')
        
        # Tabela de cálculos de lucro
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS calculos_lucro (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                usuario_id INTEGER DEFAULT 1,
                valor_investido REAL NOT NULL,
                valor_atual REAL NOT NULL,
                data_compra DATE NOT NULL,
                taxa_imposto REAL NOT NULL,
                lucro_bruto REAL NOT NULL,
                lucro_real REAL NOT NULL,
                data_calculo TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (usuario_id) REFERENCES usuarios (id)
            )
        ''')
        
        # Inserir usuário padrão se não existir
        cursor.execute('SELECT COUNT(*) FROM usuarios')
        if cursor.fetchone()[0] == 0:
            cursor.execute('''
                INSERT INTO usuarios (nome, email, perfil_investidor)
                VALUES ('Usuário Padrão', 'usuario@exemplo.com', 'moderado')
            ''')
        
        conn.commit()
        conn.close()
    
    def get_connection(self):
        """Retorna uma conexão com o banco de dados"""
        return sqlite3.connect(self.db_path)

class Ativo:
    def __init__(self, db):
        self.db = db
    
    def adicionar(self, nome, tipo, quantidade, preco_compra, data_compra=None, usuario_id=1):
        """Adiciona um novo ativo à carteira"""
        if data_compra is None:
            data_compra = datetime.now().strftime('%Y-%m-%d')
        
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO ativos (usuario_id, nome, tipo, quantidade, preco_compra, preco_atual, data_compra)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (usuario_id, nome, tipo, quantidade, preco_compra, preco_compra, data_compra))
        
        ativo_id = cursor.lastrowid
        
        # Adicionar ao histórico de preços
        cursor.execute('''
            INSERT INTO historico_precos (ativo_id, preco)
            VALUES (?, ?)
        ''', (ativo_id, preco_compra))
        
        conn.commit()
        conn.close()
        
        return ativo_id
    
    def listar(self, usuario_id=1):
        """Lista todos os ativos de um usuário"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, nome, tipo, quantidade, preco_compra, preco_atual, data_compra, data_atualizacao
            FROM ativos
            WHERE usuario_id = ? AND ativo = 1
            ORDER BY data_compra DESC
        ''', (usuario_id,))
        
        ativos = []
        for row in cursor.fetchall():
            ativo = {
                'id': row[0],
                'nome': row[1],
                'tipo': row[2],
                'quantidade': row[3],
                'preco_compra': row[4],
                'preco_atual': row[5],
                'data_compra': row[6],
                'data_atualizacao': row[7],
                'valor_total': row[3] * row[5],
                'valor_investido': row[3] * row[4],
                'rentabilidade': ((row[3] * row[5]) - (row[3] * row[4])) / (row[3] * row[4]) * 100
            }
            ativos.append(ativo)
        
        conn.close()
        return ativos
    
    def atualizar_preco(self, ativo_id, novo_preco):
        """Atualiza o preço atual de um ativo"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE ativos
            SET preco_atual = ?, data_atualizacao = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', (novo_preco, ativo_id))
        
        # Adicionar ao histórico
        cursor.execute('''
            INSERT INTO historico_precos (ativo_id, preco)
            VALUES (?, ?)
        ''', (ativo_id, novo_preco))
        
        conn.commit()
        conn.close()
    
    def remover(self, ativo_id):
        """Remove um ativo da carteira (soft delete)"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE ativos
            SET ativo = 0, data_atualizacao = CURRENT_TIMESTAMP
            WHERE id = ?
        ''', (ativo_id,))
        
        conn.commit()
        conn.close()
    
    def obter_por_id(self, ativo_id):
        """Obtém um ativo específico pelo ID"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT id, nome, tipo, quantidade, preco_compra, preco_atual, data_compra
            FROM ativos
            WHERE id = ? AND ativo = 1
        ''', (ativo_id,))
        
        row = cursor.fetchone()
        conn.close()
        
        if row:
            return {
                'id': row[0],
                'nome': row[1],
                'tipo': row[2],
                'quantidade': row[3],
                'preco_compra': row[4],
                'preco_atual': row[5],
                'data_compra': row[6]
            }
        return None

class CalculadoraLucro:
    def __init__(self, db):
        self.db = db
    
    def calcular_lucro_real(self, valor_investido, valor_atual, data_compra, taxa_imposto=0.15, usuario_id=1):
        """Calcula o lucro real considerando impostos e inflação"""
        from datetime import datetime, date
        
        # Converter data de compra para objeto datetime
        if isinstance(data_compra, str):
            data_compra = datetime.strptime(data_compra, '%Y-%m-%d').date()
        
        data_atual = date.today()
        dias_investidos = (data_atual - data_compra).days
        anos_investidos = dias_investidos / 365.25
        
        # Calcular lucro bruto
        lucro_bruto = valor_atual - valor_investido
        rentabilidade_bruta = (lucro_bruto / valor_investido) * 100 if valor_investido > 0 else 0
        
        # Calcular imposto sobre o lucro (se houver)
        imposto = max(0, lucro_bruto * taxa_imposto)
        
        # Calcular correção pela inflação (usando IPCA médio de 4.5% ao ano)
        inflacao_anual = 0.045
        valor_corrigido_inflacao = valor_investido * (1 + inflacao_anual) ** anos_investidos
        perda_inflacao = valor_corrigido_inflacao - valor_investido
        
        # Lucro real (descontando imposto e inflação)
        lucro_liquido = lucro_bruto - imposto
        lucro_real = lucro_liquido - perda_inflacao
        rentabilidade_real = (lucro_real / valor_investido) * 100 if valor_investido > 0 else 0
        
        resultado = {
            'valor_investido': valor_investido,
            'valor_atual': valor_atual,
            'dias_investidos': dias_investidos,
            'anos_investidos': round(anos_investidos, 2),
            'lucro_bruto': lucro_bruto,
            'rentabilidade_bruta': rentabilidade_bruta,
            'imposto': imposto,
            'taxa_imposto': taxa_imposto,
            'perda_inflacao': perda_inflacao,
            'lucro_liquido': lucro_liquido,
            'lucro_real': lucro_real,
            'rentabilidade_real': rentabilidade_real
        }
        
        # Salvar cálculo no banco
        self.salvar_calculo(resultado, usuario_id)
        
        return resultado
    
    def salvar_calculo(self, resultado, usuario_id=1):
        """Salva o cálculo no histórico"""
        conn = self.db.get_connection()
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO calculos_lucro 
            (usuario_id, valor_investido, valor_atual, data_compra, taxa_imposto, lucro_bruto, lucro_real)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            usuario_id,
            resultado['valor_investido'],
            resultado['valor_atual'],
            datetime.now().date() - timedelta(days=resultado['dias_investidos']),
            resultado['taxa_imposto'],
            resultado['lucro_bruto'],
            resultado['lucro_real']
        ))
        
        conn.commit()
        conn.close()

class RecomendacaoAlocacao:
    @staticmethod
    def obter_recomendacoes(perfil_investidor, idade=None, renda_mensal=None):
        """Retorna recomendações de alocação baseadas no perfil do investidor"""
        
        recomendacoes_base = {
            'conservador': {
                'renda_fixa': 70,
                'fiis': 20,
                'acoes': 10,
                'alternativo': 0
            },
            'moderado': {
                'renda_fixa': 50,
                'acoes': 30,
                'fiis': 15,
                'alternativo': 5
            },
            'arrojado': {
                'acoes': 50,
                'renda_fixa': 25,
                'alternativo': 15,
                'fiis': 10
            }
        }
        
        # Ajustar baseado na idade (se fornecida)
        recomendacao = recomendacoes_base.get(perfil_investidor, recomendacoes_base['moderado'])
        
        if idade:
            # Regra: % em renda fixa aproximadamente igual à idade
            if idade < 30:
                # Jovens podem ser mais agressivos
                if perfil_investidor != 'arrojado':
                    recomendacao['acoes'] += 10
                    recomendacao['renda_fixa'] -= 10
            elif idade > 50:
                # Mais conservador com a idade
                if perfil_investidor != 'conservador':
                    recomendacao['renda_fixa'] += 15
                    recomendacao['acoes'] -= 10
                    recomendacao['alternativo'] = max(0, recomendacao['alternativo'] - 5)
        
        # Normalizar para 100%
        total = sum(recomendacao.values())
        for categoria in recomendacao:
            recomendacao[categoria] = round((recomendacao[categoria] / total) * 100, 1)
        
        return recomendacao
    
    @staticmethod
    def analisar_carteira_atual(ativos):
        """Analisa a distribuição atual da carteira"""
        if not ativos:
            return {}
        
        total_valor = sum(ativo['valor_total'] for ativo in ativos)
        
        distribuicao = {
            'renda_fixa': 0,
            'acoes': 0,
            'fiis': 0,
            'alternativo': 0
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