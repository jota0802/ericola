# 💰 Monitor de Investimentos Pessoais

Um aplicativo minimalista e moderno para organizar e monitorar investimentos pessoais com design clean e funcionalidades essenciais.

## ✨ Funcionalidades

- ✅ **Organizar carteira** - Adicione e gerencie seus ativos
- ✅ **Acompanhar desempenho** - Visualize rentabilidade em tempo real
- ✅ **Calcular lucros reais** - Considera impostos e inflação
- ✅ **Recomendações de alocação** - Baseadas no seu perfil de investidor
- ✅ **Interface moderna** - Design minimalista com Work Sans
- ✅ **Dados locais** - Armazenamento em JSON (simples e seguro)

## 🎨 Design

- **Fonte**: Work Sans (Google Fonts)
- **Cor de fundo**: #343434 (cinza escuro)
- **Cor de destaque**: #87CEFA (azul claro)
- **Estilo**: Minimalista, limpo e responsivo

## 🛠️ Tecnologias

### Frontend
- HTML5 semântico
- CSS3 com Work Sans
- JavaScript vanilla (ES6+)
- Armazenamento local + API

### Backend
- Python 3.8+
- Flask (framework web leve)
- JSON (banco de dados simples)
- Dados estáticos para demonstração

## 🚀 Como Executar

### Opção 1: Script Automático (Windows)
```bash
# Execute o arquivo
iniciar.bat
```

### Opção 2: Manual

1. **Instalar Python 3.8+**
   - Download: https://python.org

2. **Instalar dependências**
```bash
cd backend
pip install flask python-dotenv
```

3. **Iniciar o servidor**
```bash
python simple_app.py
```

4. **Abrir o frontend**
   - Abra `frontend/index.html` no navegador
   - Ou acesse diretamente: `file:///caminho/para/frontend/index.html`

## 📁 Estrutura do Projeto

```
AFNSI/
├── frontend/                 # Interface do usuário
│   ├── index.html           # Página principal
│   ├── css/
│   │   └── style.css        # Estilos com Work Sans
│   └── js/
│       └── app.js           # Lógica da aplicação
├── backend/                  # API e lógica de negócio
│   ├── simple_app.py        # Servidor Flask principal
│   ├── simple_routes.py     # Rotas da API
│   ├── json_models.py       # Modelos de dados JSON
│   └── data/                # Armazenamento JSON
│       └── investimentos.json
├── iniciar.bat              # Script de inicialização
└── README.md               # Documentação
```

## 📊 Funcionalidades Detalhadas

### 1. Gerenciamento de Carteira
- Adicionar ativos (ações, FIIs, cripto, renda fixa)
- Visualizar quantidade, preço de compra e atual
- Calcular rentabilidade automática
- Remover ativos da carteira

### 2. Calculadora de Lucro Real
- Considera impostos (IR)
- Ajusta pela inflação (IPCA)
- Mostra lucro bruto vs. lucro real
- Calcula rentabilidade real

### 3. Análise de Desempenho
- Resumo geral da carteira
- Melhor e pior ativo
- Filtros por tipo de investimento
- Métricas de rentabilidade

### 4. Recomendações de Alocação
- **Conservador**: 70% Renda Fixa, 20% FIIs, 10% Ações
- **Moderado**: 50% Renda Fixa, 30% Ações, 15% FIIs, 5% Alternativos
- **Arrojado**: 50% Ações, 25% Renda Fixa, 15% Alternativos, 10% FIIs

## 🔧 Configuração

### Variáveis do Sistema
- **Inflação anual**: 4.5% (IPCA médio)
- **Taxa de imposto padrão**: 15%
- **Preços estáticos**: Incluí para principais ativos brasileiros
- **Simulação de variação**: ±10% para demonstração

### API Endpoints
```
GET  /api/health              # Status da API
GET  /api/ativos              # Listar carteira
POST /api/ativos              # Adicionar ativo
DEL  /api/ativos/{id}         # Remover ativo
POST /api/calcular-lucro      # Calcular lucro real
GET  /api/recomendacoes       # Obter recomendações
GET  /api/desempenho          # Dados de performance
```

## 🎯 Modo de Uso

1. **Inicie a aplicação** com `iniciar.bat`
2. **Abra o frontend** no navegador
3. **Adicione seus ativos** na aba "Carteira"
4. **Acompanhe o desempenho** na aba "Desempenho"
5. **Calcule lucros reais** na "Calculadora"
6. **Veja recomendações** baseadas no seu perfil

## 💡 Recursos Especiais

- **Responsivo**: Funciona em desktop, tablet e mobile
- **Offline**: Frontend funciona sem internet
- **Simples**: Não requer banco de dados complexo
- **Rápido**: Carregamento instantâneo
- **Seguro**: Dados armazenados localmente

## 🔄 Dados de Demonstração

O app inclui dados de exemplo:
- PETR4 (Ação) - 100 cotas
- HGLG11 (FII) - 50 cotas

## 📈 Preços Estáticos Incluídos

**Ações**: PETR4, VALE3, ITUB4, BBDC4, ABEV3, B3SA3, WEGE3...
**FIIs**: HGLG11, KNRI11, XPML11, BCFF11, MXRF11...
**Crypto**: BTC, ETH, ADA, DOT...
**Renda Fixa**: SELIC, CDI, IPCA...

## 🤝 Contribuição

Este é um projeto educacional focado em simplicidade e clareza. Sugestões são bem-vindas!

---

**Desenvolvido com ❤️ em 2024**  
*Design minimalista • Tecnologia simples • Resultado eficaz*