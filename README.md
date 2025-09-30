# 💰## ⚡ Funcionalidades

### 💼 Gestão de Carteira
- ✅ **Adicionar ativos** - Ações, FIIs, Cripto, Renda Fixa
- ✅ **Visualização clara** - Quantidade, preços e rentabilidade
- ✅ **Atualização automática** - Simulação de variação de preços
- ✅ **Remoção segura** - Confirmação antes de excluir

### 📊 Acompanhamento de Performance
- ✅ **Dashboard intuitivo** - Métricas principais em destaque
- ✅ **Filtros inteligentes** - Por tipo de ativo e período
- ✅ **Análise comparativa** - Melhor vs pior desempenho
- ✅ **Indicadores visuais** - Cores para ganhos/perdas

### 🧮 Calculadora de Lucro Real
- ✅ **Cálculo preciso** - Considera IR e inflação (IPCA)
- ✅ **Análise temporal** - Período de investimento
- ✅ **Comparação visual** - Lucro bruto vs real
- ✅ **Simulação flexível** - Diferentes cenários de taxa

### 🎯 Recomendações Personalizadas
- ✅ **Perfis de investidor** - Conservador, Moderado, Arrojado
- ✅ **Alocação sugerida** - Baseada em boas práticas
- ✅ **Visualização gráfica** - Barras de porcentagem
- ✅ **Diversificação** - Equilibrio entre risco e retorno

### 🔧 Recursos Técnicos
- ✅ **Interface responsiva** - Mobile, tablet e desktop
- ✅ **Dados persistentes** - LocalStorage + API opcional
- ✅ **Modo offline** - Funciona sem internet
- ✅ **Performance otimizada** - Carregamento instantâneo de Investimentos Pessoais

Um aplicativo minimalista e moderno para organizar e monitorar investimentos pessoais com design clean e funcionalidades essenciais.

## ✨ Funcionalidades

- ✅ **Organizar carteira** - Adicione e gerencie seus ativos
- ✅ **Acompanhar desempenho** - Visualize rentabilidade em tempo real
- ✅ **Calcular lucros reais** - Considera impostos e inflação
- ✅ **Recomendações de alocação** - Baseadas no seu perfil de investidor
- ✅ **Interface moderna** - Design minimalista com Work Sans
- ✅ **Dados locais** - Armazenamento em JSON (simples e seguro)

## 📅 Cronograma de Desenvolvimento (8 Semanas)

### Semana 1-2: Fundação e Planejamento
- **Semana 1**: Definição de requisitos e wireframes
  - Análise de necessidades do usuário
  - Esboços de interface minimalista
  - Escolha da paleta de cores (#343434 + #87CEFA)
  - Estruturação inicial do projeto

- **Semana 2**: Setup base e estrutura HTML
  - Criação da estrutura de pastas
  - HTML semântico com tabs navegáveis
  - Integração do Google Fonts (Work Sans)
  - Sistema de navegação básico

### Semana 3-4: Frontend Core
- **Semana 3**: CSS e Design System
  - Implementação do design minimalista
  - Sistema de cores e tipografia
  - Layout responsivo com Grid/Flexbox
  - Componentes visuais (cards, botões, formulários)

- **Semana 4**: JavaScript e Interatividade
  - Lógica de navegação entre tabs
  - Gerenciamento de estado local
  - Formulários interativos
  - Sistema de validação básica

### Semana 5-6: Backend e API
- **Semana 5**: Arquitetura Backend
  - Decisão por JSON ao invés de SQL (simplicidade)
  - Estrutura de dados e modelos
  - Setup do Flask minimalista
  - Endpoints REST básicos

- **Semana 6**: Integração Frontend-Backend
  - Conexão API com interface
  - Sistema de fallback (dados locais)
  - Tratamento de erros
  - Testes de integração

### Semana 7-8: Funcionalidades Avançadas
- **Semana 7**: Calculadora e Recomendações
  - Algoritmo de cálculo de lucro real
  - Sistema de recomendações por perfil
  - Dados estáticos para demonstração
  - Métricas de performance da carteira

- **Semana 8**: Finalização e Deploy
  - Script de inicialização automática
  - Documentação completa
  - Testes finais em diferentes cenários
  - Preparação para demonstração

## 🎯 Metodologia de Desenvolvimento

### Princípios Aplicados
- **KISS** (Keep It Simple, Stupid): Priorizar simplicidade
- **Mobile First**: Design responsivo desde o início
- **Progressive Enhancement**: Funcionalidades incrementais
- **Separation of Concerns**: Frontend/Backend bem separados

### Ferramentas Utilizadas
- **Design**: Figma para wireframes (conceitual)
- **Versionamento**: Git com commits semânticos
- **Testing**: Testes manuais e validação de UX
- **Documentation**: README abrangente e código comentado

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

### 🎯 Opção 1: Execução Rápida (Recomendada)
```bash
# Para Windows
iniciar.bat

# Para Linux/Mac (criar script similar)
./iniciar.sh
```

### ⚙️ Opção 2: Instalação Manual

#### Pré-requisitos
- Python 3.8+ ([Download aqui](https://python.org))
- Navegador moderno (Chrome, Firefox, Edge)
- Terminal/Prompt de comando

#### Passo a passo

1. **Clone ou baixe o projeto**
```bash
git clone [repositorio]
cd AFNSI
```

2. **Configure o backend**
```bash
cd backend
pip install flask python-dotenv
mkdir data  # Criar diretório de dados
```

3. **Inicie o servidor**
```bash
python simple_app.py
```

4. **Abra o frontend**
   - Navegue até `frontend/index.html`
   - Abra no navegador
   - Ou use: `file:///[caminho-completo]/frontend/index.html`

### 🔍 Verificação da Instalação

- ✅ Backend rodando: `http://localhost:5000`
- ✅ API funcionando: `http://localhost:5000/api/health`
- ✅ Frontend acessível via arquivo HTML
- ✅ Console sem erros JavaScript

### 🆘 Solução de Problemas

**Erro: Python não encontrado**
- Instale Python 3.8+ do site oficial
- Adicione ao PATH do sistema

**Erro: Módulo flask não encontrado**
```bash
pip install flask
```

**Erro: CORS**
- Use um servidor local ou abra direto via arquivo
- O frontend funciona offline

**Frontend não carrega dados**
- Verifique se o backend está rodando
- O app funciona com dados de demonstração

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

## 🔮 Roadmap de Melhorias Futuras

### 📈 Versão 2.0 (Próximos 3 meses)
- [ ] **Gráficos interativos** com Chart.js
- [ ] **Exportação de relatórios** em PDF
- [ ] **Backup automático** da carteira
- [ ] **Modo escuro/claro** alternável
- [ ] **Notificações** de performance

### 🌐 Versão 3.0 (6 meses)
- [ ] **API real de cotações** (Alpha Vantage/Yahoo)
- [ ] **Autenticação de usuários**
- [ ] **Múltiplas carteiras**
- [ ] **Compartilhamento seguro**
- [ ] **App mobile** (PWA)

### 🚀 Versão 4.0 (1 ano)
- [ ] **Inteligência artificial** para recomendações
- [ ] **Análise técnica** básica
- [ ] **Alertas personalizados**
- [ ] **Integração bancária** (Open Banking)
- [ ] **Comunidade de investidores**

## 🤝 Contribuição

Este projeto foi desenvolvido com foco educacional e simplicidade. Contribuições são bem-vindas!

### Como Contribuir
1. **Fork** o projeto
2. **Crie uma branch** para sua feature
3. **Commit** suas mudanças
4. **Push** para a branch
5. **Abra um Pull Request**

### Guidelines
- Mantenha a simplicidade
- Siga os padrões de código
- Teste suas alterações
- Documente novas funcionalidades

---

**Desenvolvido com ❤️ em 2024**  
*Design minimalista • Tecnologia simples • Resultado eficaz*

### 📝 Licença
Este projeto é livre para uso educacional e pessoal.

### 📧 Contato
Para dúvidas ou sugestões, abra uma issue no repositório.