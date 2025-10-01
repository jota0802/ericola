# 🚀 Como Rodar Código - Guia Completo para Iniciantes

Este guia vai te ensinar **passo a passo** como executar o código do Monitor de Investimentos, mesmo se você nunca programou antes!

## 📋 Índice
1. [Antes de Começar](#antes-de-começar)
2. [Instalando o Python](#instalando-o-python)
3. [Verificando se Tudo Está Certo](#verificando-se-tudo-está-certo)
4. [Rodando o Projeto](#rodando-o-projeto)
5. [Problemas Comuns e Soluções](#problemas-comuns-e-soluções)
6. [Entendendo o que Acontece](#entendendo-o-que-acontece)
7. [Dicas Extras](#dicas-extras)

---

## 📝 Antes de Começar

### O que é "rodar código"?
"Rodar código" significa fazer o computador executar as instruções que escrevemos. É como dar vida ao nosso programa!

### O que você vai precisar:
- ✅ Um computador com Windows (este guia é para Windows)
- ✅ Conexão com internet (só para instalar)
- ✅ 15-30 minutos do seu tempo
- ✅ Paciência (é normal dar erro no início!)

### Não se preocupe se:
- ❌ Você nunca usou o terminal/prompt de comando
- ❌ Você não sabe o que é Python
- ❌ Você tem medo de "quebrar" alguma coisa
- ❌ Parece complicado no início

**Vamos juntos, passo a passo! 🤝**

---

## 🐍 Instalando o Python

### Passo 1: Baixar o Python

1. **Abra seu navegador** (Chrome, Firefox, Edge...)
2. **Digite na barra de endereço**: `python.org`
3. **Clique em "Downloads"** (geralmente fica no topo da página)
4. **Clique no botão amarelo** que diz "Download Python 3.xx.x"

![Dica Visual: Procure um botão amarelo grande escrito "Download Python"]

### Passo 2: Instalar o Python

1. **Vá na pasta Downloads** do seu computador
2. **Clique duas vezes** no arquivo baixado (algo como `python-3.xx.x.exe`)
3. **⚠️ IMPORTANTE**: Marque a caixinha **"Add Python to PATH"** 
   - Esta caixinha fica no final da janela de instalação
   - É MUITO importante marcar ela!
4. **Clique em "Install Now"**
5. **Aguarde** a instalação terminar (pode demorar alguns minutos)
6. **Clique em "Close"** quando terminar

### Por que preciso do Python?
O Python é a "linguagem" que nosso servidor backend entende. É como se fosse o "tradutor" entre o nosso código e o computador.

---

## ✅ Verificando se Tudo Está Certo

### Passo 1: Abrir o Prompt de Comando

**Método 1 (Mais Fácil):**
1. **Pressione a tecla Windows** (⊞) + **R** ao mesmo tempo
2. **Digite**: `cmd`
3. **Pressione Enter**

**Método 2:**
1. **Clique no menu Iniciar** (botão Windows)
2. **Digite**: `prompt de comando`
3. **Clique** no resultado que aparecer

### Passo 2: Testar o Python

Uma janela preta vai abrir (não se assuste, é normal!). Digite exatamente:

```cmd
python --version
```

**Pressione Enter** depois de digitar.

**✅ Se deu certo**: Você vai ver algo como `Python 3.11.2`

**❌ Se deu erro**: Veja a seção [Problemas Comuns](#problemas-comuns-e-soluções)

### Passo 3: Instalar o Flask

O Flask é uma ferramenta que ajuda a criar servidores web. 

**Opção 1 - Instalar só o Flask:**
```cmd
pip install flask
```

**Opção 2 - Instalar tudo de uma vez (Recomendado):**
```cmd
cd backend
pip install -r requirements.txt
```

> **💡 O que é requirements.txt?**  
> É um arquivo que lista todas as bibliotecas que o projeto precisa. É como uma "lista de compras" para o Python!

**Pressione Enter** e aguarde. Você vai ver um monte de texto passando (é normal!).

**✅ Se deu certo**: No final vai aparecer algo como `Successfully installed flask-2.x.x`

---

## 🎯 Rodando o Projeto

### Método 1: Jeito Mais Fácil (Recomendado)

1. **Abra a pasta** `C:\Users\jvfra\Desktop\AFNSI`
2. **Procure o arquivo** `iniciar.bat`
3. **Clique duas vezes** nele
4. **Aguarde** abrir uma janela preta e o navegador
5. **Pronto!** O projeto está rodando

### Método 2: Jeito Manual (Para Aprender)

#### Passo 1: Navegar até a pasta do projeto

No prompt de comando que você abriu, digite:

```cmd
cd C:\Users\jvfra\Desktop\AFNSI
```

**Pressione Enter**

> **💡 Dica**: `cd` significa "change directory" (mudar pasta)

#### Passo 2: Entrar na pasta do backend

```cmd
cd backend
```

**Pressione Enter**

#### Passo 3: Rodar o servidor

```cmd
python app.py
```

**Pressione Enter**

**✅ Se deu certo**: Você vai ver mensagens como:
```
📁 Pasta 'data' criada para armazenar seus investimentos
==================================================
🚀 MONITOR DE INVESTIMENTOS INICIANDO...
==================================================
🌐 API funcionando em: http://127.0.0.1:5000
```

#### Passo 4: Abrir o site

1. **Abra uma nova aba** no seu navegador
2. **Navegue até a pasta** `frontend` dentro de `AFNSI`
3. **Clique duas vezes** no arquivo `index.html`

**OU**

1. **Digite na barra do navegador**: `file:///C:/Users/jvfra/Desktop/AFNSI/frontend/index.html`

---

## 🚨 Problemas Comuns e Soluções

### Problema 1: "python não é reconhecido como comando"

**Causa**: Python não foi adicionado ao PATH durante a instalação.

**Solução**:
1. **Desinstale o Python** (Painel de Controle > Programas)
2. **Baixe novamente** do python.org
3. **Reinstale** marcando **"Add Python to PATH"**

### Problema 2: "Pasta não encontrada"

**Causa**: O caminho da pasta está errado.

**Solução**:
1. **Abra o Explorador de Arquivos**
2. **Navegue** até onde está o projeto
3. **Clique na barra de endereço** e copie o caminho
4. **Use esse caminho** no comando `cd`

### Problema 3: "Módulo flask não encontrado"

**Causa**: Flask não foi instalado corretamente.

**Solução**:
```cmd
pip install flask
```

### Problema 4: "Porta já está em uso"

**Causa**: Outro programa está usando a porta 5000.

**Solução**:
1. **Feche** outras janelas do prompt de comando
2. **Reinicie** o computador
3. **Tente novamente**

### Problema 5: O site não carrega dados

**Causa**: O backend não está rodando.

**Solução**:
1. **Verifique** se a janela do prompt de comando ainda está aberta
2. **Se fechou**, rode o servidor novamente
3. **Deixe a janela aberta** enquanto usa o site

---

## 🧠 Entendendo o que Acontece

### O que é o Backend?
O **backend** é a parte do programa que fica "nos bastidores". É como a cozinha de um restaurante - você não vê, mas é onde a comida é preparada.

**No nosso projeto**:
- Arquivo: `app.py`
- Função: Recebe pedidos do site e envia respostas
- Roda em: `http://localhost:5000`

### O que é o Frontend?
O **frontend** é a parte que você vê e interage. É como o salão do restaurante - onde você se senta e faz o pedido.

**No nosso projeto**:
- Arquivo: `index.html`
- Função: Mostra a interface bonita
- Roda em: Seu navegador

### Como eles conversam?
1. **Você clica** em "Adicionar investimento" (frontend)
2. **O site envia** uma mensagem para o servidor (API)
3. **O servidor processa** e salva no arquivo JSON (backend)
4. **O servidor responde** "OK, salvei!" (API)
5. **O site atualiza** a tela com o novo investimento (frontend)

### Arquivos Importantes:

```
AFNSI/
├── backend/
│   ├── app.py                 ← 🖥️ Servidor principal
│   ├── routes.py              ← 🛣️ URLs do site
│   └── json_models.py         ← 💾 Como salvar dados
├── frontend/
│   ├── index.html             ← 🎨 Página principal
│   ├── css/style.css          ← 🎨 Design e cores
│   └── js/app.js              ← ⚡ Interatividade
└── iniciar.bat                ← 🚀 Clique duplo para rodar
```

---

## 💡 Dicas Extras

### Para Parar o Servidor
- **Vá na janela preta** (prompt de comando)
- **Pressione**: `Ctrl + C`
- **Aguarde** aparecer a mensagem de confirmação

### Para Rodar Novamente
- **No prompt de comando**, digite: `python simple_app.py`
- **OU** clique duas vezes em `iniciar.bat`

### Se Quiser Fazer Modificações

1. **Pare o servidor** (Ctrl + C)
2. **Faça suas alterações** nos arquivos
3. **Salve** os arquivos
4. **Rode o servidor novamente**
5. **Recarregue** a página no navegador (F5)

### Editores de Código Recomendados
- **VS Code** (gratuito e popular)
- **Notepad++** (simples e leve)
- **Sublime Text** (elegante)

### Comandos Úteis no Prompt

```cmd
cd pasta_nome          # Entra numa pasta
cd ..                  # Volta uma pasta
dir                    # Lista arquivos da pasta atual
cls                    # Limpa a tela
python arquivo.py      # Roda um arquivo Python
pip install pacote     # Instala uma biblioteca
```

### Atalhos Úteis
- **Ctrl + C**: Para programas em execução
- **Ctrl + L**: Limpa a tela (em alguns terminais)
- **Seta para cima**: Repete o último comando
- **Tab**: Completa nomes de arquivos/pastas

---

## 🎓 Próximos Passos

Agora que você conseguiu rodar o projeto, experimente:

1. **Adicionar** seus próprios investimentos
2. **Modificar** as cores no arquivo `style.css`
3. **Alterar** textos no arquivo `index.html`
4. **Estudar** o código Python nos arquivos do backend

### Links Úteis para Continuar Aprendendo:
- **Python.org**: Tutorial oficial do Python
- **W3Schools**: HTML, CSS e JavaScript
- **YouTube**: Busque "Python para iniciantes"
- **MDN Web Docs**: Documentação completa de web

---

## 🆘 Ainda com Dúvidas?

### O que fazer se nada funcionar:
1. **Reinicie** o computador
2. **Tente instalar** o Python novamente
3. **Verifique** se todos os arquivos estão na pasta certa
4. **Pesquise no Google** a mensagem de erro exata

### Lembre-se:
- **É normal** dar erro no início
- **Todo programador** já passou por isso
- **Cada erro** é uma oportunidade de aprender
- **Seja paciente** consigo mesmo

---

**🎉 Parabéns por chegar até aqui!**

Agora você sabe como rodar código e está no caminho para se tornar um desenvolvedor. Continue praticando e explorando! 🚀

---

*📝 Este guia foi feito com ❤️ para iniciantes em programação.*