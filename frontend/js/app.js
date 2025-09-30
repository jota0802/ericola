// Estado da aplicação
let carteira = [];
let contadorId = 1;

// Configurações
const API_BASE_URL = 'http://localhost:5000/api';
const USE_API = true; // Mudar para false para usar apenas localStorage

// Dados estáticos para demonstração
const DADOS_DEMONSTRACAO = {
    ativos: [
        {
            id: 1,
            nome: 'PETR4',
            tipo: 'Ação',
            quantidade: 100,
            preco_compra: 30.50,
            preco_atual: 32.50,
            data_compra: '2024-01-15'
        },
        {
            id: 2,
            nome: 'HGLG11',
            tipo: 'FII',
            quantidade: 50,
            preco_compra: 160.00,
            preco_atual: 165.20,
            data_compra: '2024-02-10'
        }
    ]
};

// Inicialização
document.addEventListener('DOMContentLoaded', function() {
    inicializarApp();
    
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

// Função para inicializar a app
async function inicializarApp() {
    try {
        if (USE_API) {
            // Tentar conectar com a API
            const response = await fetch(`${API_BASE_URL}/health`);
            if (response.ok) {
                console.log('✅ Conectado com a API');
                await carregarCarteiraAPI();
            } else {
                console.log('⚠️ API não disponível, usando dados locais');
                carregarDadosDemonstracao();
            }
        } else {
            carregarDadosDemonstracao();
        }
    } catch (error) {
        console.log('⚠️ Erro ao conectar com API, usando dados de demonstração');
        carregarDadosDemonstracao();
    }
    
    atualizarResumo();
}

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

// Carregar dados da API
async function carregarCarteiraAPI() {
    try {
        const response = await fetch(`${API_BASE_URL}/ativos`);
        const data = await response.json();
        
        if (data.success) {
            carteira = data.ativos;
            carregarCarteira();
        }
    } catch (error) {
        console.error('Erro ao carregar carteira da API:', error);
        carregarDadosDemonstracao();
    }
}

// Carregar dados de demonstração
function carregarDadosDemonstracao() {
    carteira = DADOS_DEMONSTRACAO.ativos.map(ativo => {
        const valorTotal = ativo.quantidade * ativo.preco_atual;
        const valorInvestido = ativo.quantidade * ativo.preco_compra;
        return {
            ...ativo,
            valor_total: valorTotal,
            valor_investido: valorInvestido,
            rentabilidade: ((valorTotal - valorInvestido) / valorInvestido) * 100
        };
    });
    carregarCarteira();
    console.log('🎯 Usando dados de demonstração');
}

// Gerenciamento da Carteira
async function adicionarAtivo() {
    const nome = document.getElementById('ativo-nome').value.trim();
    const tipo = document.getElementById('ativo-tipo').value.trim();
    const quantidade = parseFloat(document.getElementById('ativo-quantidade').value);
    const preco = parseFloat(document.getElementById('ativo-preco').value);
    
    if (!nome || !tipo || !quantidade || !preco) {
        alert('Por favor, preencha todos os campos');
        return;
    }
    
    try {
        if (USE_API) {
            // Adicionar via API
            const response = await fetch(`${API_BASE_URL}/ativos`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    nome: nome,
                    tipo: tipo,
                    quantidade: quantidade,
                    preco_compra: preco,
                    data_compra: new Date().toISOString().split('T')[0]
                })
            });
            
            const data = await response.json();
            
            if (data.success) {
                await carregarCarteiraAPI();
                atualizarResumo();
                limparFormulario();
                console.log('✅ Ativo adicionado via API');
            } else {
                alert('Erro ao adicionar ativo: ' + data.error);
            }
        } else {
            // Adicionar localmente
            const novoAtivo = {
                id: contadorId++,
                nome: nome,
                tipo: tipo,
                quantidade: quantidade,
                preco_compra: preco,
                preco_atual: preco,
                data_compra: new Date().toISOString().split('T')[0],
                valor_total: quantidade * preco,
                valor_investido: quantidade * preco,
                rentabilidade: 0
            };
            
            carteira.push(novoAtivo);
            carregarCarteira();
            atualizarResumo();
            limparFormulario();
            
            // Simular variação de preço
            setTimeout(() => {
                const variacao = (Math.random() * 0.2) - 0.1; // -10% a +10%
                novoAtivo.preco_atual = novoAtivo.preco_compra * (1 + variacao);
                novoAtivo.valor_total = novoAtivo.quantidade * novoAtivo.preco_atual;
                novoAtivo.rentabilidade = ((novoAtivo.valor_total - novoAtivo.valor_investido) / novoAtivo.valor_investido) * 100;
                carregarCarteira();
                atualizarResumo();
            }, 2000);
        }
    } catch (error) {
        console.error('Erro ao adicionar ativo:', error);
        alert('Erro ao adicionar ativo. Tente novamente.');
    }
}

async function removerAtivo(id) {
    if (confirm('Tem certeza que deseja remover este ativo da carteira?')) {
        try {
            if (USE_API) {
                const response = await fetch(`${API_BASE_URL}/ativos/${id}`, {
                    method: 'DELETE'
                });
                
                const data = await response.json();
                
                if (data.success) {
                    await carregarCarteiraAPI();
                    atualizarResumo();
                    console.log('✅ Ativo removido via API');
                } else {
                    alert('Erro ao remover ativo: ' + data.error);
                }
            } else {
                carteira = carteira.filter(ativo => ativo.id !== id);
                carregarCarteira();
                atualizarResumo();
            }
        } catch (error) {
            console.error('Erro ao remover ativo:', error);
            alert('Erro ao remover ativo. Tente novamente.');
        }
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
        const valorTotal = ativo.valor_total || (ativo.quantidade * ativo.preco_atual);
        const valorInvestido = ativo.valor_investido || (ativo.quantidade * ativo.preco_compra);
        const rentabilidade = ativo.rentabilidade || (((valorTotal - valorInvestido) / valorInvestido) * 100);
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

// Atualizar resumo da carteira
function atualizarResumo() {
    let valorTotal = 0;
    let valorInvestido = 0;
    
    carteira.forEach(ativo => {
        valorTotal += ativo.valor_total || (ativo.quantidade * ativo.preco_atual);
        valorInvestido += ativo.valor_investido || (ativo.quantidade * ativo.preco_compra);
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
    if (ativos.length === 0) {
        return {
            valorTotal: 0,
            valorInvestido: 0,
            rentabilidadeGeral: 0,
            melhorAtivo: null,
            piorAtivo: null,
            totalAtivos: 0
        };
    }
    
    let valorTotal = 0;
    let valorInvestido = 0;
    let melhorAtivo = ativos[0];
    let piorAtivo = ativos[0];
    
    ativos.forEach(ativo => {
        const vTotal = ativo.valor_total || (ativo.quantidade * ativo.preco_atual);
        const vInvestido = ativo.valor_investido || (ativo.quantidade * ativo.preco_compra);
        const rentabilidade = ativo.rentabilidade || (((vTotal - vInvestido) / vInvestido) * 100);
        
        valorTotal += vTotal;
        valorInvestido += vInvestido;
        
        if (rentabilidade > (melhorAtivo.rentabilidade || 0)) {
            melhorAtivo = ativo;
        }
        
        if (rentabilidade < (piorAtivo.rentabilidade || 0)) {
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
async function calcularLucroReal() {
    const valorInvestido = parseFloat(document.getElementById('valor-investido').value);
    const valorAtual = parseFloat(document.getElementById('valor-atual').value);
    const dataCompra = document.getElementById('data-compra').value;
    const taxaImposto = parseFloat(document.getElementById('taxa-imposto').value) / 100;
    
    if (!valorInvestido || !valorAtual || !dataCompra) {
        alert('Por favor, preencha todos os campos obrigatórios');
        return;
    }
    
    try {
        if (USE_API) {
            // Usar API para cálculo
            const response = await fetch(`${API_BASE_URL}/calcular-lucro`, {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({
                    valor_investido: valorInvestido,
                    valor_atual: valorAtual,
                    data_compra: dataCompra,
                    taxa_imposto: taxaImposto
                })
            });
            
            const data = await response.json();
            
            if (data.success) {
                exibirResultadoCalculo(data.resultado);
            } else {
                alert('Erro no cálculo: ' + data.error);
            }
        } else {
            // Cálculo local simplificado
            const dataCompraObj = new Date(dataCompra);
            const dataAtual = new Date();
            const diasInvestidos = Math.floor((dataAtual - dataCompraObj) / (1000 * 60 * 60 * 24));
            const anosInvestidos = diasInvestidos / 365;
            
            const lucroBruto = valorAtual - valorInvestido;
            const rentabilidadeBruta = (lucroBruto / valorInvestido) * 100;
            const imposto = lucroBruto > 0 ? lucroBruto * taxaImposto : 0;
            const inflacaoAnual = 0.045;
            const valorCorrigido = valorInvestido * Math.pow(1 + inflacaoAnual, anosInvestidos);
            const perdaInflacao = valorCorrigido - valorInvestido;
            const lucroReal = lucroBruto - imposto - perdaInflacao;
            const rentabilidadeReal = (lucroReal / valorInvestido) * 100;
            
            exibirResultadoCalculo({
                valor_investido: valorInvestido,
                valor_atual: valorAtual,
                lucro_bruto: lucroBruto,
                rentabilidade_bruta: rentabilidadeBruta,
                imposto: imposto,
                perda_inflacao: perdaInflacao,
                lucro_real: lucroReal,
                rentabilidade_real: rentabilidadeReal,
                dias_investidos: diasInvestidos
            });
        }
    } catch (error) {
        console.error('Erro no cálculo:', error);
        alert('Erro ao calcular. Tente novamente.');
    }
}

function exibirResultadoCalculo(resultado) {
    const container = document.getElementById('resultado-calculo');
    
    container.innerHTML = `
        <h3>Resultado do Cálculo</h3>
        <div class="result-item">
            <span class="result-label">Valor Investido:</span>
            <span class="result-value">R$ ${resultado.valor_investido.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</span>
        </div>
        <div class="result-item">
            <span class="result-label">Valor Atual:</span>
            <span class="result-value">R$ ${resultado.valor_atual.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</span>
        </div>
        <div class="result-item">
            <span class="result-label">Lucro Bruto:</span>
            <span class="result-value ${resultado.lucro_bruto >= 0 ? 'positive' : 'negative'}">
                R$ ${resultado.lucro_bruto.toLocaleString('pt-BR', { minimumFractionDigits: 2 })} 
                (${resultado.rentabilidade_bruta.toFixed(2)}%)
            </span>
        </div>
        <div class="result-item">
            <span class="result-label">Imposto:</span>
            <span class="result-value negative">- R$ ${resultado.imposto.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</span>
        </div>
        <div class="result-item">
            <span class="result-label">Perda por Inflação:</span>
            <span class="result-value negative">- R$ ${resultado.perda_inflacao.toLocaleString('pt-BR', { minimumFractionDigits: 2 })}</span>
        </div>
        <div class="result-item" style="border-top: 2px solid #87CEFA; padding-top: 15px; margin-top: 15px;">
            <span class="result-label"><strong>Lucro Real:</strong></span>
            <span class="result-value ${resultado.lucro_real >= 0 ? 'positive' : 'negative'}">
                <strong>R$ ${resultado.lucro_real.toLocaleString('pt-BR', { minimumFractionDigits: 2 })} 
                (${resultado.rentabilidade_real.toFixed(2)}%)</strong>
            </span>
        </div>
        <div class="result-item">
            <span class="result-label">Período de Investimento:</span>
            <span class="result-value">${resultado.dias_investidos} dias</span>
        </div>
    `;
}

// Recomendações de Alocação (versão simplificada)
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
    
    const recomendacoes = {
        conservador: [
            { categoria: 'Renda Fixa', descricao: 'CDBs, Tesouro Direto, LCIs', porcentagem: 70 },
            { categoria: 'Fundos Imobiliários', descricao: 'FIIs para diversificação', porcentagem: 20 },
            { categoria: 'Ações', descricao: 'Ações de empresas consolidadas', porcentagem: 10 }
        ],
        moderado: [
            { categoria: 'Renda Fixa', descricao: 'Base sólida conservadora', porcentagem: 50 },
            { categoria: 'Ações', descricao: 'Empresas estabelecidas', porcentagem: 30 },
            { categoria: 'FIIs', descricao: 'Fundos imobiliários', porcentagem: 15 },
            { categoria: 'Alternativos', descricao: 'ETFs e outros', porcentagem: 5 }
        ],
        arrojado: [
            { categoria: 'Ações', descricao: 'Crescimento e value', porcentagem: 50 },
            { categoria: 'Renda Fixa', descricao: 'Base mínima', porcentagem: 25 },
            { categoria: 'Alternativos', descricao: 'ETFs, criptos, REITs', porcentagem: 15 },
            { categoria: 'FIIs', descricao: 'Renda passiva', porcentagem: 10 }
        ]
    };
    
    const recsParaPerfil = recomendacoes[perfil] || [];
    
    container.innerHTML = recsParaPerfil.map(rec => `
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