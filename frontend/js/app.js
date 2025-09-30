// Estado da aplicação
let carteira = JSON.parse(localStorage.getItem('carteira')) || [];
let contadorId = parseInt(localStorage.getItem('contadorId')) || 1;

// Configurações
const API_BASE_URL = 'http://localhost:5000/api';

// Inicialização
document.addEventListener('DOMContentLoaded', function() {
    carregarCarteira();
    atualizarResumo();
    
    // Evento para Enter nos inputs
    document.addEventListener('keypress', function(e) {
        if (e.key === 'Enter') {
            const activeTab = document.querySelector('.tab-content.active').id;
            if (activeTab === 'carteira') {
                adicionarAtivo();
            } else if (activeTab === 'calculadora') {
                calcularLucroReal();
            }
        }
    });
});

// Navegação entre tabs
function showTab(tabName) {
    // Remover classe active de todos os tabs
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    document.querySelectorAll('.tab-button').forEach(button => {
        button.classList.remove('active');
    });
    
    // Ativar tab selecionado
    document.getElementById(tabName).classList.add('active');
    event.target.classList.add('active');
    
    // Carregar dados específicos do tab
    if (tabName === 'desempenho') {
        carregarDesempenho();
    } else if (tabName === 'recomendacoes') {
        gerarRecomendacoes();
    }
}

// Gerenciamento da Carteira
function adicionarAtivo() {
    const nome = document.getElementById('ativo-nome').value.trim();
    const tipo = document.getElementById('ativo-tipo').value.trim();
    const quantidade = parseFloat(document.getElementById('ativo-quantidade').value);
    const preco = parseFloat(document.getElementById('ativo-preco').value);
    
    if (!nome || !tipo || !quantidade || !preco) {
        alert('Por favor, preencha todos os campos');
        return;
    }
    
    const novoAtivo = {
        id: contadorId++,
        nome: nome,
        tipo: tipo,
        quantidade: quantidade,
        precoCompra: preco,
        precoAtual: preco, // Inicialmente igual ao preço de compra
        dataCompra: new Date().toISOString().split('T')[0]
    };
    
    carteira.push(novoAtivo);
    salvarDados();
    carregarCarteira();
    atualizarResumo();
    limparFormulario();
    
    // Simular busca de preço atual
    buscarPrecoAtual(novoAtivo.id, novoAtivo.nome, novoAtivo.tipo);
}

function removerAtivo(id) {
    if (confirm('Tem certeza que deseja remover este ativo da carteira?')) {
        carteira = carteira.filter(ativo => ativo.id !== id);
        salvarDados();
        carregarCarteira();
        atualizarResumo();
    }
}

function carregarCarteira() {
    const lista = document.getElementById('lista-ativos');
    
    if (carteira.length === 0) {
        lista.innerHTML = `
            <div class="empty-state">
                <h3>Sua carteira está vazia</h3>
                <p>Adicione seu primeiro investimento para começar</p>
            </div>
        `;
        return;
    }
    
    lista.innerHTML = carteira.map(ativo => {
        const valorTotal = ativo.quantidade * ativo.precoAtual;
        const valorInvestido = ativo.quantidade * ativo.precoCompra;
        const rentabilidade = ((valorTotal - valorInvestido) / valorInvestido) * 100;
        const lucro = valorTotal - valorInvestido;
        
        return `
            <div class="investment-item">
                <div>
                    <h4>${ativo.nome}</h4>
                    <div class="tipo">${ativo.tipo}</div>
                </div>
                <div>
                    <strong>Qtd:</strong> ${ativo.quantidade.toLocaleString('pt-BR')}
                </div>
                <div class="valor">
                    R$ ${valorTotal.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}
                </div>
                <div class="rentabilidade ${rentabilidade >= 0 ? 'positiva' : 'negativa'}">
                    ${rentabilidade.toFixed(2)}%
                    <br><small>R$ ${lucro.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</small>
                </div>
                <button onclick="removerAtivo(${ativo.id})">Remover</button>
            </div>
        `;
    }).join('');
}

function limparFormulario() {
    document.getElementById('ativo-nome').value = '';
    document.getElementById('ativo-tipo').value = '';
    document.getElementById('ativo-quantidade').value = '';
    document.getElementById('ativo-preco').value = '';
}

// Simulação de busca de preços atuais
function buscarPrecoAtual(id, nome, tipo) {
    // Simular variação de preço entre -10% e +15%
    setTimeout(() => {
        const ativo = carteira.find(a => a.id === id);
        if (ativo) {
            const variacao = (Math.random() * 0.25) - 0.1; // -10% a +15%
            ativo.precoAtual = ativo.precoCompra * (1 + variacao);
            salvarDados();
            carregarCarteira();
            atualizarResumo();
        }
    }, 2000);
}

// Atualizar resumo da carteira
function atualizarResumo() {
    let valorTotal = 0;
    let valorInvestido = 0;
    
    carteira.forEach(ativo => {
        valorTotal += ativo.quantidade * ativo.precoAtual;
        valorInvestido += ativo.quantidade * ativo.precoCompra;
    });
    
    const lucroTotal = valorTotal - valorInvestido;
    const rentabilidadeTotal = valorInvestido > 0 ? ((valorTotal - valorInvestido) / valorInvestido) * 100 : 0;
    
    document.getElementById('valor-total').textContent = 
        `R$ ${valorTotal.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}`;
    
    const rentabilidadeElement = document.getElementById('rentabilidade-total');
    rentabilidadeElement.textContent = `${rentabilidadeTotal.toFixed(2)}%`;
    rentabilidadeElement.className = rentabilidadeTotal >= 0 ? 'positiva' : 'negativa';
    
    const lucroElement = document.getElementById('lucro-total');
    lucroElement.textContent = `R$ ${lucroTotal.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}`;
    lucroElement.className = lucroTotal >= 0 ? 'positiva' : 'negativa';
}

// Desempenho
function carregarDesempenho() {
    const tipoFiltro = document.getElementById('tipo-filtro').value;
    const periodoFiltro = document.getElementById('periodo-filtro').value;
    
    // Filtrar ativos por tipo
    let ativosFiltrados = carteira;
    if (tipoFiltro !== 'todos') {
        ativosFiltrados = carteira.filter(ativo => 
            ativo.tipo.toLowerCase().includes(tipoFiltro.toLowerCase())
        );
    }
    
    // Calcular resumo de performance
    const resumo = calcularResumoPerformance(ativosFiltrados);
    exibirResumoPerformance(resumo);
}

function calcularResumoPerformance(ativos) {
    let valorTotal = 0;
    let valorInvestido = 0;
    let melhorAtivo = null;
    let piorAtivo = null;
    let melhorRentabilidade = -Infinity;
    let piorRentabilidade = Infinity;
    
    ativos.forEach(ativo => {
        const valorAtual = ativo.quantidade * ativo.precoAtual;
        const valorCompra = ativo.quantidade * ativo.precoCompra;
        const rentabilidade = ((valorAtual - valorCompra) / valorCompra) * 100;
        
        valorTotal += valorAtual;
        valorInvestido += valorCompra;
        
        if (rentabilidade > melhorRentabilidade) {
            melhorRentabilidade = rentabilidade;
            melhorAtivo = ativo;
        }
        
        if (rentabilidade < piorRentabilidade) {
            piorRentabilidade = rentabilidade;
            piorAtivo = ativo;
        }
    });
    
    return {
        valorTotal,
        valorInvestido,
        rentabilidadeGeral: valorInvestido > 0 ? ((valorTotal - valorInvestido) / valorInvestido) * 100 : 0,
        melhorAtivo,
        piorAtivo,
        totalAtivos: ativos.length
    };
}

function exibirResumoPerformance(resumo) {
    const container = document.getElementById('resumo-desempenho');
    
    if (resumo.totalAtivos === 0) {
        container.innerHTML = `
            <div class="empty-state">
                <h3>Nenhum ativo encontrado</h3>
                <p>Adicione investimentos para ver o desempenho</p>
            </div>
        `;
        return;
    }
    
    container.innerHTML = `
        <div class="performance-card">
            <h4>Valor Total</h4>
            <div class="value">R$ ${resumo.valorTotal.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</div>
        </div>
        <div class="performance-card">
            <h4>Rentabilidade Geral</h4>
            <div class="value ${resumo.rentabilidadeGeral >= 0 ? 'positiva' : 'negativa'}">
                ${resumo.rentabilidadeGeral.toFixed(2)}%
            </div>
        </div>
        <div class="performance-card">
            <h4>Melhor Ativo</h4>
            <div class="value">${resumo.melhorAtivo ? resumo.melhorAtivo.nome : 'N/A'}</div>
        </div>
        <div class="performance-card">
            <h4>Total de Ativos</h4>
            <div class="value">${resumo.totalAtivos}</div>
        </div>
    `;
}

// Calculadora de Lucros Reais
function calcularLucroReal() {
    const valorInvestido = parseFloat(document.getElementById('valor-investido').value);
    const valorAtual = parseFloat(document.getElementById('valor-atual').value);
    const dataCompra = document.getElementById('data-compra').value;
    const taxaImposto = parseFloat(document.getElementById('taxa-imposto').value) / 100;
    
    if (!valorInvestido || !valorAtual || !dataCompra) {
        alert('Por favor, preencha todos os campos obrigatórios');
        return;
    }
    
    // Calcular período
    const dataCompraObj = new Date(dataCompra);
    const dataAtual = new Date();
    const diasInvestidos = Math.floor((dataAtual - dataCompraObj) / (1000 * 60 * 60 * 24));
    const anosInvestidos = diasInvestidos / 365;
    
    // Calcular lucro bruto
    const lucroBruto = valorAtual - valorInvestido;
    const rentabilidadeBruta = (lucroBruto / valorInvestido) * 100;
    
    // Calcular imposto (apenas sobre o lucro)
    const imposto = lucroBruto > 0 ? lucroBruto * taxaImposto : 0;
    
    // Calcular inflação (aproximação IPCA médio 4.5% ao ano)
    const inflacaoAnual = 0.045;
    const valorCorrigido = valorInvestido * Math.pow(1 + inflacaoAnual, anosInvestidos);
    const perdaInflacao = valorCorrigido - valorInvestido;
    
    // Lucro real
    const lucroReal = lucroBruto - imposto - perdaInflacao;
    const rentabilidadeReal = (lucroReal / valorInvestido) * 100;
    
    exibirResultadoCalculo({
        valorInvestido,
        valorAtual,
        lucroBruto,
        rentabilidadeBruta,
        imposto,
        perdaInflacao,
        lucroReal,
        rentabilidadeReal,
        diasInvestidos
    });
}

function exibirResultadoCalculo(resultado) {
    const container = document.getElementById('resultado-calculo');
    
    container.innerHTML = `
        <h3>Resultado do Cálculo</h3>
        <div class="result-item">
            <span class="result-label">Valor Investido:</span>
            <span class="result-value">R$ ${resultado.valorInvestido.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</span>
        </div>
        <div class="result-item">
            <span class="result-label">Valor Atual:</span>
            <span class="result-value">R$ ${resultado.valorAtual.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</span>
        </div>
        <div class="result-item">
            <span class="result-label">Lucro Bruto:</span>
            <span class="result-value ${resultado.lucroBruto >= 0 ? 'positive' : 'negative'}">
                R$ ${resultado.lucroBruto.toLocaleString('pt-BR', { minimumFractionDigits: 2 })} 
                (${resultado.rentabilidadeBruta.toFixed(2)}%)
            </span>
        </div>
        <div class="result-item">
            <span class="result-label">Imposto:</span>
            <span class="result-value negative">- R$ ${resultado.imposto.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</span>
        </div>
        <div class="result-item">
            <span class="result-label">Perda por Inflação:</span>
            <span class="result-value negative">- R$ ${resultado.perdaInflacao.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</span>
        </div>
        <div class="result-item" style="border-top: 2px solid #87CEFA; padding-top: 15px; margin-top: 15px;">
            <span class="result-label"><strong>Lucro Real:</strong></span>
            <span class="result-value ${resultado.lucroReal >= 0 ? 'positive' : 'negative'}">
                <strong>R$ ${resultado.lucroReal.toLocaleString('pt-BR', { minimumFractionDigits: 2 })} 
                (${resultado.rentabilidadeReal.toFixed(2)}%)</strong>
            </span>
        </div>
        <div class="result-item">
            <span class="result-label">Período de Investimento:</span>
            <span class="result-value">${resultado.diasInvestidos} dias</span>
        </div>
    `;
}

// Recomendações de Alocação
function gerarRecomendacoes() {
    const perfil = document.getElementById('perfil-investidor').value;
    const container = document.getElementById('recomendacoes-alocacao');
    
    if (!perfil) {
        container.innerHTML = `
            <div class="empty-state">
                <h3>Selecione seu perfil</h3>
                <p>Escolha seu perfil de investidor para receber recomendações personalizadas</p>
            </div>
        `;
        return;
    }
    
    const recomendacoes = obterRecomendacoesPorPerfil(perfil);
    
    container.innerHTML = recomendacoes.map(rec => `
        <div class="recommendation-item">
            <h4>${rec.categoria}</h4>
            <p>${rec.descricao}</p>
            <div class="allocation-bar">
                <div class="allocation-fill" style="width: ${rec.porcentagem}%"></div>
            </div>
            <div style="text-align: right; margin-top: 5px; font-weight: bold;">
                ${rec.porcentagem}%
            </div>
        </div>
    `).join('');
}

function obterRecomendacoesPorPerfil(perfil) {
    const recomendacoes = {
        conservador: [
            {
                categoria: 'Renda Fixa',
                descricao: 'CDBs, Tesouro Direto, LCIs - Baixo risco e rentabilidade previsível',
                porcentagem: 70
            },
            {
                categoria: 'Fundos Imobiliários',
                descricao: 'FIIs - Diversificação com renda passiva',
                porcentagem: 20
            },
            {
                categoria: 'Ações',
                descricao: 'Ações de empresas consolidadas - Crescimento moderado',
                porcentagem: 10
            }
        ],
        moderado: [
            {
                categoria: 'Renda Fixa',
                descricao: 'Base sólida com títulos conservadores',
                porcentagem: 50
            },
            {
                categoria: 'Ações',
                descricao: 'Ações de empresas estabelecidas',
                porcentagem: 30
            },
            {
                categoria: 'Fundos Imobiliários',
                descricao: 'FIIs para diversificação',
                porcentagem: 15
            },
            {
                categoria: 'Ativos Alternativos',
                descricao: 'ETFs, fundos multimercado',
                porcentagem: 5
            }
        ],
        arrojado: [
            {
                categoria: 'Ações',
                descricao: 'Ações de crescimento e value investing',
                porcentagem: 50
            },
            {
                categoria: 'Renda Fixa',
                descricao: 'Base mínima para estabilidade',
                porcentagem: 25
            },
            {
                categoria: 'Ativos Alternativos',
                descricao: 'ETFs internacionais, criptomoedas, REITs',
                porcentagem: 15
            },
            {
                categoria: 'Fundos Imobiliários',
                descricao: 'FIIs para renda passiva',
                porcentagem: 10
            }
        ]
    };
    
    return recomendacoes[perfil] || [];
}

// Persistência de dados
function salvarDados() {
    localStorage.setItem('carteira', JSON.stringify(carteira));
    localStorage.setItem('contadorId', contadorId.toString());
}

// Adicionar event listeners para filtros
document.addEventListener('DOMContentLoaded', function() {
    const tipoFiltro = document.getElementById('tipo-filtro');
    const periodoFiltro = document.getElementById('periodo-filtro');
    
    if (tipoFiltro) {
        tipoFiltro.addEventListener('change', carregarDesempenho);
    }
    
    if (periodoFiltro) {
        periodoFiltro.addEventListener('change', carregarDesempenho);
    }
});

// Função para importar/exportar dados (futura implementação)
function exportarDados() {
    const dados = {
        carteira: carteira,
        dataExportacao: new Date().toISOString()
    };
    
    const blob = new Blob([JSON.stringify(dados, null, 2)], { type: 'application/json' });
    const url = URL.createObjectURL(blob);
    const a = document.createElement('a');
    a.href = url;
    a.download = `carteira_investimentos_${new Date().toISOString().split('T')[0]}.json`;
    a.click();
    URL.revokeObjectURL(url);
}

function importarDados(event) {
    const file = event.target.files[0];
    if (!file) return;
    
    const reader = new FileReader();
    reader.onload = function(e) {
        try {
            const dados = JSON.parse(e.target.result);
            if (dados.carteira && Array.isArray(dados.carteira)) {
                carteira = dados.carteira;
                contadorId = Math.max(...carteira.map(a => a.id), 0) + 1;
                salvarDados();
                carregarCarteira();
                atualizarResumo();
                alert('Dados importados com sucesso!');
            }
        } catch (error) {
            alert('Erro ao importar dados. Verifique se o arquivo está correto.');
        }
    };
    reader.readAsText(file);
}