# 🎯 Monitor de Investimentos - Projeto para Iniciantes

Um aplicativo web **educativo** para aprender programação enquanto monitora investimentos pessoais. Perfeito para quem está começando a programar!

## 🎓 Por que este projeto é ideal para iniciantes?

- **Código Simples**: Conceitos básicos de Python, HTML, CSS e JavaScript
- **Sem APIs Externas**: Tudo funciona com dados estáticos (sem complexidade)
- **Estrutura Clara**: Fácil de entender e modificar
- **Documentação Completa**: Cada parte explicada passo a passo
- **Tecnologias Básicas**: Sem frameworks complexos ou bibliotecas avançadas

## ✨ O que você vai aprender

### Frontend (Parte Visual)
- **HTML5**: Como estruturar uma página web
- **CSS3**: Design bonito com cores e tipografia
- **JavaScript**: Interatividade e manipulação de dados
- **Design Responsivo**: Site que funciona no celular e computador

### Backend (Parte do Servidor)  
- **Python Básico**: Classes, funções e manipulação de arquivos
- **Flask**: Como criar um servidor web simples
- **JSON**: Como salvar e carregar dados
- **APIs**: Como o frontend "conversa" com o backend

## �️ Tecnologias Simples

- **Python** - Linguagem fácil de aprender
- **Flask** - Framework web minimalista  
- **HTML/CSS/JS** - Tecnologias básicas da web
- **JSON** - Formato simples para dados
- **Google Fonts** - Fontes bonitas e gratuitas

## 📁 Como o Projeto está Organizado

```
AFNSI/
├── frontend/                    # Parte que o usuário vê
│   ├── index.html              # Página principal (HTML)
│   ├── css/
│   │   └── style.css           # Design e cores (CSS)
│   └── js/
│       └── app.js              # Interatividade (JavaScript)
├── backend/                     # Parte do servidor
│   ├── app.py                  # Servidor principal (Python)
│   ├── routes.py               # URLs e respostas (Python)
│   └── json_models.py          # Como salvar dados (Python)
├── data/                        # Onde ficam os dados
│   └── investimentos.json      # Arquivo com os investimentos
├── iniciar.bat                 # Clique duplo para rodar tudo
└── README.md                   # Este arquivo explicativo
```

## 📅 Cronograma de Desenvolvimento (8 Semanas)

### **Semana 1-2: Fundação e Planejamento**
- **Semana 1**: Aprendendo conceitos básicos
  - Instalação do Python e configuração do ambiente
  - Primeiros passos com HTML, CSS e JavaScript
  - Entendimento de como frontend e backend funcionam
  - Criação da estrutura básica de pastas

- **Semana 2**: Criando a base visual
  - Desenvolvimento da página HTML principal
  - Sistema de navegação por abas
  - Integração do Google Fonts (Work Sans)
  - Layout básico e responsivo

### **Semana 3-4: Frontend e Design**
- **Semana 3**: Estilização e design
  - CSS completo com paleta de cores (#343434 + #87CEFA)
  - Design dos formulários e cards
  - Sistema responsivo para mobile e desktop
  - Componentes visuais (botões, inputs, cards)

- **Semana 4**: Interatividade JavaScript
  - Lógica de navegação entre abas
  - Validação de formulários
  - Manipulação do DOM (adicionar/remover elementos)
  - Sistema de dados temporários (localStorage)

### **Semana 5-6: Backend Python**
- **Semana 5**: Aprendendo Flask e Python
  - Conceitos básicos de Python (classes, funções, listas)
  - Instalação e configuração do Flask
  - Criação do primeiro servidor web
  - Entendimento de rotas e endpoints

- **Semana 6**: Sistema de dados e APIs
  - Criação dos modelos de dados em JSON
  - Desenvolvimento das rotas da API
  - Conexão entre frontend e backend
  - Testes das funcionalidades básicas

### **Semana 7-8: Funcionalidades e Finalização**
- **Semana 7**: Implementando funcionalidades
  - Calculadora de lucros reais
  - Sistema de recomendações por perfil
  - Dados estáticos para demonstração
  - Tratamento de erros e validações

- **Semana 8**: Polimento e documentação
  - Scripts de inicialização automática
  - Documentação completa do código
  - Testes finais em diferentes cenários
  - Criação do guia para iniciantes

### **⏱️ Tempo Total Estimado**
- **Para iniciantes**: 60-80 horas (8-10 horas por semana)
- **Com experiência básica**: 40-50 horas (5-6 horas por semana)
- **Incluindo aprendizado**: +20 horas estudando conceitos

> **💡 Dica**: Este cronograma assume estudo progressivo. É normal levar mais tempo no início!

## 🎨 Design Minimalista

- **Fonte**: Work Sans (bonita e fácil de ler)
- **Cor de fundo**: #343434 (cinza escuro elegante)
- **Cor de destaque**: #87CEFA (azul claro suave)
- **Estilo**: Limpo, simples e profissional

## 🚀 Como Usar (Super Fácil!)

> **🎓 PRIMEIRA VEZ PROGRAMANDO?**  
> Leia primeiro o guia completo: **[COMO-RODAR-CODIGO.md](COMO-RODAR-CODIGO.md)**  
> Ele explica TUDO passo a passo, mesmo se você nunca programou!

### Opção 1: Clique Duplo (Mais Fácil)
1. Clique duas vezes no arquivo `iniciar.bat`
2. Espere abrir o navegador
3. Pronto! Já está funcionando

### Opção 2: Passo a Passo Manual

1. **Instale o Python** (se não tiver)
   - Vá em [python.org](https://python.org) 
   - Baixe a versão mais recente
   - Instale marcando "Add to PATH"

2. **Abra o prompt de comando**
   - Pressione `Win + R`
   - Digite `cmd` e dê Enter

3. **Navegue até a pasta do projeto**
   ```cmd
   cd C:\Users\jvfra\Desktop\AFNSI
   ```

4. **Instale o Flask**
   ```cmd
   pip install flask
   ```

5. **Rode o servidor**
   ```cmd
   cd backend
   python app.py
   ```

6. **Abra o site**
   - Vá na pasta `frontend`
   - Clique duas vezes em `index.html`

## ✨ Funcionalidades do App

### 1. 💰 Minha Carteira
- Adicionar investimentos (ações, fundos, etc.)
- Ver quanto você tem de cada um
- Calcular se está ganhando ou perdendo dinheiro

### 2. 📊 Desempenho  
- Gráfico simples mostrando seus ganhos
- Qual investimento está indo melhor
- Resumo de tudo que você tem

### 3. 🧮 Calculadora de Lucro
- Digite quanto você investiu
- Digite quanto vale hoje
- O app calcula seu lucro real (descontando impostos)

### 4. 🎯 Recomendações
- Baseado no seu perfil (conservador, moderado, arrojado)
- Sugestões de como dividir seus investimentos
- Dicas simples e fáceis de entender

## � Como Estudar o Código

### 1. Comece pelo HTML (`frontend/index.html`)
- Veja como a página está estruturada
- Entenda as 4 abas principais
- Note como os elementos têm IDs e classes

### 2. Depois vá para o CSS (`frontend/css/style.css`)
- Veja como as cores são definidas
- Entenda o layout responsivo
- Note como a fonte Work Sans é aplicada

### 3. Estude o JavaScript (`frontend/js/app.js`)
- Como as abas funcionam
- Como os dados são salvos no navegador
- Como o frontend "fala" com o backend

### 4. Por fim, o Python Backend
- `simple_app.py`: Como criar um servidor web
- `json_models.py`: Como organizar dados em classes
- `simple_routes.py`: Como criar URLs que respondem

## 🔧 Modificações Fáceis para Praticar

### Iniciante
- Mude as cores no CSS
- Adicione mais tipos de investimento
- Modifique os textos das recomendações

### Intermediário  
- Adicione um novo tipo de gráfico
- Crie uma nova aba na interface
- Implemente uma nova funcionalidade de cálculo

### Avançado
- Adicione autenticação de usuário
- Conecte com uma API real de cotações
- Implemente backup automático

## 🎯 Dados de Exemplo Inclusos

O app já vem com alguns investimentos de exemplo:
- **PECOS**: R$ 30,50 (exemplo de ação)
- **BCFF11**: R$ 85,20 (exemplo de fundo imobiliário)
- **BTC**: R$ 150.000,00 (exemplo de criptomoeda)

Estes são apenas exemplos estáticos para você aprender!

## 💡 Dicas de Estudo

1. **Leia o código linha por linha** - Não tenha pressa
2. **Faça pequenas mudanças** - Veja o que acontece
3. **Use o console do navegador** - Aperte F12 para ver erros
4. **Comente o código** - Adicione suas próprias explicações
5. **Desenhe a arquitetura** - Entenda como tudo se conecta

## 🤔 Dúvidas Frequentes

**P: Preciso saber programação avançada?**  
R: Não! Este projeto foi feito especificamente para iniciantes.

**P: Funciona sem internet?**  
R: Sim! Tudo funciona offline com dados estáticos.

**P: Posso modificar o código?**  
R: Claro! É exatamente para isso que serve.

**P: Como adiciono meus investimentos reais?**  
R: Substitua os dados de exemplo pelos seus próprios dados.

**P: Posso usar dados reais da bolsa?**  
R: Pode! Mas isso é mais avançado. Comece com dados estáticos.

## 🎉 Próximos Passos

Depois de entender este projeto, você pode:

1. **Aprender frameworks** - React, Vue.js para frontend
2. **Estudar bancos de dados** - SQLite, PostgreSQL  
3. **Explorar APIs reais** - Yahoo Finance, Alpha Vantage
4. **Aprender deploy** - Como colocar na internet
5. **Estudar segurança** - Como proteger dados dos usuários

## � Recursos para Continuar Aprendendo

- **Python**: [Python.org](https://python.org)
- **Web Development**: [MDN Web Docs](https://developer.mozilla.org)
- **Flask**: [Flask Documentation](https://flask.palletsprojects.com)
- **JavaScript**: [JavaScript.info](https://javascript.info)

---

**🎓 Feito especialmente para quem está aprendendo a programar!**  
*Simples • Educativo • Prático*

### 📝 Licença
Este projeto é totalmente livre para uso educacional.

### � Dúvidas?
- Leia o código com calma
- Teste pequenas modificações  
- Use o Google para pesquisar conceitos
- Pratique, pratique, pratique!