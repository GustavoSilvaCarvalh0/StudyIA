// app.js — StudyAI Frontend (José - Frontend)
// Versão: 1.3 | Sessão VCC: 2026-06-22
// Regra: JavaScript Vanilla. Zero bibliotecas. Offline-First (RNF03).
// Contrato de API: conforme SCHEMA.md ("JSON is Law")
// v1.3: Painel de Configurações de IA, Qtd. Questões dinâmica, Motor de Exportação Blob.

'use strict';

// ── 1. REFERÊNCIAS DOM ────────────────────────────────────────────────────
const inputMateria    = document.getElementById('input-materia');
const selectResumo    = document.getElementById('select-resumo');
const selectAtividade = document.getElementById('select-atividade');
const inputQtdQuestoes = document.getElementById('input-qtd-questoes');
const dropZone        = document.getElementById('drop-zone');
const inputArquivos   = document.getElementById('input-arquivos');
const dropContent     = document.getElementById('drop-content');
const previewLista    = document.getElementById('preview-lista');
const fileCounter     = document.getElementById('file-counter');
const checkLgpd       = document.getElementById('check-lgpd');
const btnGerar        = document.getElementById('btn-gerar');
const statusMsg       = document.getElementById('status-msg');

const secaoConfig     = document.getElementById('secao-config');
const secaoResultado  = document.getElementById('secao-resultado');
const resultadoNome   = document.getElementById('resultado-materia-nome');
const resumoTexto     = document.getElementById('resumo-texto');
const perguntasLista  = document.getElementById('perguntas-lista');
const btnCorrigir     = document.getElementById('btn-corrigir');
const placar          = document.getElementById('placar');
const btnNovaSessao   = document.getElementById('btn-nova-sessao');

const tabResumo    = document.getElementById('tab-resumo');
const tabSimulado  = document.getElementById('tab-simulado');
const painelResumo = document.getElementById('painel-resumo');
const painelSimulado = document.getElementById('painel-simulado');

// Painel de Configurações de IA
const btnAbrirIaConfig  = document.getElementById('btn-abrir-ia-config');
const btnFecharIaConfig = document.getElementById('btn-fechar-ia-config');
const btnSalvarIaConfig = document.getElementById('btn-salvar-ia-config');
const painelIaConfig    = document.getElementById('painel-ia-config');
const inputApiKey       = document.getElementById('input-api-key');
const grupoApiKey       = document.getElementById('grupo-api-key');

// Botões de Download
const btnBaixarResumo   = document.getElementById('btn-baixar-resumo');
const btnBaixarSimulado = document.getElementById('btn-baixar-simulado');
const btnBaixarGabarito = document.getElementById('btn-baixar-gabarito');

// ── 2. ESTADO LOCAL ───────────────────────────────────────────────────────
let arquivosSelecionados = [];   // FileList acumulada
let materiaIdAtual = null;       // id retornado por /api/registrar
let respostasCorretas = {};      // { "pergunta-N": "Opção A" }
let dadosResultadoAtual = null;  // cache da resposta do /api/processar para exports

// Configurações do motor de IA (persistidas em memória durante a sessão)
let iaConfig = {
  modo: 'local',    // 'local' | 'online'
  provider: 'gemini', // 'gemini' | 'openai'
  apiKey: ''
};

// ── 3. PAINEL DE CONFIGURAÇÕES DE IA ──────────────────────────────────────

/** Abre o painel lateral de configurações de IA. */
function abrirPainelIa() {
  painelIaConfig.hidden = false;
  btnAbrirIaConfig.setAttribute('aria-expanded', 'true');
  btnFecharIaConfig.focus();
}

/** Fecha o painel lateral. */
function fecharPainelIa() {
  painelIaConfig.hidden = true;
  btnAbrirIaConfig.setAttribute('aria-expanded', 'false');
  btnAbrirIaConfig.focus();
}

btnAbrirIaConfig.addEventListener('click', abrirPainelIa);
btnFecharIaConfig.addEventListener('click', fecharPainelIa);

// Fechar ao pressionar Escape
document.addEventListener('keydown', (e) => {
  if (e.key === 'Escape' && !painelIaConfig.hidden) fecharPainelIa();
});

// Mostrar/ocultar campo de API Key conforme o modo selecionado
document.querySelectorAll('input[name="ia-modo"]').forEach((radio) => {
  radio.addEventListener('change', () => {
    grupoApiKey.hidden = radio.value !== 'online';
  });
});

// Trocar tutorial conforme o provider selecionado
const tutorialGemini = document.getElementById('tutorial-gemini');
const tutorialOpenai = document.getElementById('tutorial-openai');

document.querySelectorAll('input[name="ia-provider"]').forEach((radio) => {
  radio.addEventListener('change', () => {
    const isOpenAI = radio.value === 'openai';
    tutorialGemini.hidden =  isOpenAI;
    tutorialOpenai.hidden = !isOpenAI;
    inputApiKey.placeholder = isOpenAI
      ? 'Cole sua chave OpenAI (sk-proj-...) aqui'
      : 'Cole sua chave Gemini (AIzaSy...) aqui';
  });
});

// Salvar configurações no estado local
btnSalvarIaConfig.addEventListener('click', () => {
  const modoSelecionado     = document.querySelector('input[name="ia-modo"]:checked');
  const providerSelecionado = document.querySelector('input[name="ia-provider"]:checked');
  iaConfig.modo     = modoSelecionado     ? modoSelecionado.value     : 'local';
  iaConfig.provider = providerSelecionado ? providerSelecionado.value : 'gemini';
  iaConfig.apiKey   = inputApiKey.value.trim();

  const nomeProvider = iaConfig.provider === 'openai' ? 'OpenAI (GPT-4o Mini)' : 'Google Gemini';
  const nomeModo = iaConfig.modo === 'local' ? '💻 Offline (Ollama)' : `☁️ Online (${nomeProvider})`;

  // Feedback visual rápido
  btnSalvarIaConfig.querySelector('.btn-primary__icon').textContent = '✅';
  mostrarStatus(`Modo de IA salvo: ${nomeModo}`, 'ok');
  setTimeout(() => fecharPainelIa(), 800);
});

// ── 4. DRAG & DROP + SELEÇÃO DE ARQUIVOS ──────────────────────────────────
dropZone.addEventListener('click', () => inputArquivos.click());

dropZone.addEventListener('keydown', (e) => {
  if (e.key === 'Enter' || e.key === ' ') {
    e.preventDefault();
    inputArquivos.click();
  }
});

dropZone.addEventListener('dragover', (e) => {
  e.preventDefault();
  dropZone.classList.add('drop-zone--ativo');
});

dropZone.addEventListener('dragleave', () => {
  dropZone.classList.remove('drop-zone--ativo');
});

dropZone.addEventListener('drop', (e) => {
  e.preventDefault();
  dropZone.classList.remove('drop-zone--ativo');
  adicionarArquivos(Array.from(e.dataTransfer.files));
});

inputArquivos.addEventListener('change', () => {
  adicionarArquivos(Array.from(inputArquivos.files));
  inputArquivos.value = '';   // Reset para permitir selecionar o mesmo arquivo novamente
});

/**
 * Adiciona arquivos válidos ao estado local (sem duplicatas — RN01 client-side).
 * Tipos permitidos: PDF, DOCX, MP3 (RS01).
 */
function adicionarArquivos(novos) {
  const TIPOS = ['application/pdf', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document', 'audio/mpeg', 'audio/mp4', 'audio/x-m4a'];
  const EXTENSOES = ['.pdf', '.docx', '.mp3', '.m4a'];

  novos.forEach((arquivo) => {
    const ext = arquivo.name.toLowerCase().slice(arquivo.name.lastIndexOf('.'));
    const tipoOk = TIPOS.includes(arquivo.type) || EXTENSOES.includes(ext);

    if (!tipoOk) {
      mostrarStatus(`Arquivo ignorado: "${arquivo.name}" — tipo não suportado.`, 'info');
      return;
    }

    const duplicado = arquivosSelecionados.some((f) => f.name === arquivo.name);
    if (duplicado) {
      mostrarStatus(`Arquivo "${arquivo.name}" já foi adicionado (RN01).`, 'info');
      return;
    }

    arquivosSelecionados.push(arquivo);
  });

  renderizarPreview();
  atualizarBotaoGerar();
}

/** Renderiza as tags de preview dos arquivos selecionados. */
function renderizarPreview() {
  previewLista.innerHTML = '';

  if (arquivosSelecionados.length === 0) {
    dropContent.style.display = 'flex';
    fileCounter.textContent = '';
    return;
  }

  dropContent.style.display = 'none';

  arquivosSelecionados.forEach((arquivo) => {
    const tag = document.createElement('span');
    tag.className = 'preview-tag';
    tag.textContent = arquivo.name;
    tag.title = arquivo.name;
    previewLista.appendChild(tag);
  });

  const n = arquivosSelecionados.length;
  fileCounter.textContent = `${n} arquivo${n > 1 ? 's' : ''} selecionado${n > 1 ? 's' : ''}`;
}

// ── 5. VALIDAÇÃO E HABILITAÇÃO DO BOTÃO ───────────────────────────────────
[inputMateria, checkLgpd].forEach((el) => {
  el.addEventListener('input', atualizarBotaoGerar);
  el.addEventListener('change', atualizarBotaoGerar);
});

function atualizarBotaoGerar() {
  const materiaOk  = inputMateria.value.trim().length >= 2;
  const arquivosOk = arquivosSelecionados.length > 0;
  const lgpdOk     = checkLgpd.checked;
  btnGerar.disabled = !(materiaOk && arquivosOk && lgpdOk);
}

// ── 6. AÇÃO PRINCIPAL: GERAR MATERIAL ────────────────────────────────────
btnGerar.addEventListener('click', async () => {
  limparStatus();
  btnGerar.disabled = true;
  btnGerar.classList.add('btn-primary--carregando');
  btnGerar.querySelector('.btn-primary__icon').textContent = '⏳';

  try {
    // Passo 1: Registrar a matéria (POST /api/registrar)
    const resRegistro = await fetch('/api/registrar', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        nome_materia: inputMateria.value.trim(),
        configuracao: {
          tamanho_resumo:  selectResumo.value,
          tipo_perguntas:  selectAtividade.value
        }
      })
    });

    if (!resRegistro.ok) {
      const erroJson = await resRegistro.json().catch(() => ({}));
      throw new Error(erroJson.erro || `Erro ${resRegistro.status} ao registrar matéria.`);
    }

    const dadosRegistro = await resRegistro.json();
    materiaIdAtual = dadosRegistro.materia_id;

    // Passo 2: Enviar arquivos + configuração (POST /api/processar)
    const formData = new FormData();
    formData.append('materia_id',          materiaIdAtual);
    formData.append('tamanho_resumo',      selectResumo.value);
    formData.append('tipo_perguntas',      selectAtividade.value);
    formData.append('quantidade_questoes', inputQtdQuestoes.value);
    formData.append('modo_ia',             iaConfig.modo);
    formData.append('api_key',             iaConfig.apiKey);
    formData.append('provider',            iaConfig.provider);
    arquivosSelecionados.forEach((arquivo) => formData.append('arquivos[]', arquivo));

    const resProcessar = await fetch('/api/processar', {
      method: 'POST',
      body: formData
    });

    if (!resProcessar.ok) {
      const erroJson = await resProcessar.json().catch(() => ({}));
      throw new Error(erroJson.erro || `Erro ${resProcessar.status} ao processar arquivos.`);
    }

    const resultado = await resProcessar.json();
    dadosResultadoAtual = resultado;  // cache para exportação
    exibirResultado(resultado);

  } catch (erro) {
    mostrarStatus(erro.message || 'Erro desconhecido. Verifique o servidor.', 'erro');
    btnGerar.disabled = false;
  } finally {
    btnGerar.classList.remove('btn-primary--carregando');
    btnGerar.querySelector('.btn-primary__icon').textContent = '⚡';
  }
});

// ── 7. EXIBIÇÃO DE RESULTADOS ─────────────────────────────────────────────
/**
 * Exibe a seção de resultado com resumo e simulado.
 * @param {Object} dados - Resposta do /api/processar conforme SCHEMA.md
 */
function exibirResultado(dados) {
  // Atualiza header do card de resultado
  resultadoNome.textContent = dados.nome_materia || '';

  // ── Resumo ──
  resumoTexto.textContent = dados.resumo || 'Nenhum resumo disponível.';

  // ── Perguntas ──
  respostasCorretas = {};
  perguntasLista.innerHTML = '';

  if (Array.isArray(dados.perguntas) && dados.perguntas.length > 0) {
    dados.perguntas.forEach((pergunta, idx) => {
      const radioName = `pergunta-${idx}`;
      respostasCorretas[radioName] = pergunta.resposta_correta;

      const bloco = document.createElement('div');
      bloco.className = 'pergunta-bloco';
      bloco.setAttribute('role', 'group');
      bloco.setAttribute('aria-labelledby', `enunciado-${idx}`);

      const enunciado = document.createElement('p');
      enunciado.className = 'pergunta-enunciado';
      enunciado.id = `enunciado-${idx}`;
      enunciado.textContent = `${idx + 1}. ${pergunta.enunciado}`;
      bloco.appendChild(enunciado);

      const lista = document.createElement('ul');
      lista.className = 'opcoes-lista';

      (pergunta.opcoes || []).forEach((opcao) => {
        const li = document.createElement('li');
        li.className = 'opcao-item';

        const radio = document.createElement('input');
        radio.type = 'radio';
        radio.name = radioName;
        radio.id = `${radioName}-${opcao}`;
        radio.value = opcao;
        radio.className = 'opcao-radio';
        radio.setAttribute('aria-label', opcao);

        const label = document.createElement('label');
        label.htmlFor = radio.id;
        label.className = 'opcao-label';
        label.textContent = opcao;

        li.appendChild(radio);
        li.appendChild(label);
        lista.appendChild(li);
      });

      bloco.appendChild(lista);
      perguntasLista.appendChild(bloco);
    });
  } else {
    perguntasLista.innerHTML = '<p style="color: var(--texto-secundario); font-size: 0.9rem;">Nenhuma pergunta disponível.</p>';
  }

  // Exibe a seção de resultado e oculta o formulário
  secaoConfig.hidden = true;
  secaoResultado.hidden = false;
  secaoResultado.scrollIntoView({ behavior: 'smooth' });
  ativarAba('resumo');
}

// ── 8. MOTOR DE EXPORTAÇÃO (Blob Offline-First) ──────────────────────

/**
 * Gera um download de arquivo a partir de texto via Blob.
 * @param {string} conteudo - Texto a ser baixado.
 * @param {string} nomeArquivo - Nome do arquivo gerado.
 * @param {string} tipo - MIME type (padrão: text/plain).
 */
function baixarBlob(conteudo, nomeArquivo, tipo = 'text/plain;charset=utf-8') {
  const blob = new Blob([conteudo], { type: tipo });
  const url  = URL.createObjectURL(blob);
  const link = document.createElement('a');
  link.href     = url;
  link.download = nomeArquivo;
  link.click();
  URL.revokeObjectURL(url);
}

/** Sanitiza nome de arquivo removendo caracteres inválidos. */
function sanitizarNome(nome) {
  return (nome || 'material').replace(/[^a-zA-Z0-9_\-à-üÀ-Ü ]/g, '_').trim();
}

btnBaixarResumo.addEventListener('click', () => {
  if (!dadosResultadoAtual) return;
  const nome = sanitizarNome(dadosResultadoAtual.nome_materia);
  const conteudo = [
    `# Resumo: ${dadosResultadoAtual.nome_materia}`,
    `> Gerado por StudyAI em ${new Date().toLocaleString('pt-BR')}`,
    '',
    dadosResultadoAtual.resumo || ''
  ].join('\n');
  baixarBlob(conteudo, `resumo_${nome}.md`, 'text/markdown;charset=utf-8');
});

btnBaixarSimulado.addEventListener('click', () => {
  if (!dadosResultadoAtual) return;
  const nome      = sanitizarNome(dadosResultadoAtual.nome_materia);
  const perguntas = dadosResultadoAtual.perguntas || [];
  const linhas = [
    `# Simulado: ${dadosResultadoAtual.nome_materia}`,
    `> Gerado por StudyAI | ${perguntas.length} questões`,
    ''
  ];
  perguntas.forEach((q, i) => {
    linhas.push(`## Questão ${i + 1}`);
    linhas.push(q.enunciado || '');
    (q.opcoes || []).forEach((op) => linhas.push(`- ${op}`));
    linhas.push('');
  });
  baixarBlob(linhas.join('\n'), `simulado_${nome}.md`, 'text/markdown;charset=utf-8');
});

btnBaixarGabarito.addEventListener('click', () => {
  if (!dadosResultadoAtual) return;
  const nome      = sanitizarNome(dadosResultadoAtual.nome_materia);
  const perguntas = dadosResultadoAtual.perguntas || [];
  const linhas = [
    `# Gabarito Completo: ${dadosResultadoAtual.nome_materia}`,
    `> Gerado por StudyAI | ${perguntas.length} questões`,
    ''
  ];
  perguntas.forEach((q, i) => {
    linhas.push(`## Questão ${i + 1}: ${q.enunciado || ''}`);
    (q.opcoes || []).forEach((op) => {
      const marcador = op === q.resposta_correta ? '✅' : '⬜';
      linhas.push(`${marcador} ${op}`);
    });
    linhas.push(`\n**Resposta Correta:** ${q.resposta_correta || 'N/A'}`);
    linhas.push('');
  });
  baixarBlob(linhas.join('\n'), `gabarito_${nome}.md`, 'text/markdown;charset=utf-8');
});

// ── 9. ABAS ───────────────────────────────────────────────────────────────
tabResumo.addEventListener('click', () => ativarAba('resumo'));
tabSimulado.addEventListener('click', () => ativarAba('simulado'));

function ativarAba(nome) {
  const isResumo = nome === 'resumo';

  tabResumo.classList.toggle('tab--active', isResumo);
  tabSimulado.classList.toggle('tab--active', !isResumo);
  tabResumo.setAttribute('aria-selected', isResumo);
  tabSimulado.setAttribute('aria-selected', !isResumo);

  painelResumo.classList.toggle('tab-panel--active', isResumo);
  painelSimulado.classList.toggle('tab-panel--active', !isResumo);
  painelResumo.hidden = !isResumo;
  painelSimulado.hidden = isResumo;

  if (!isResumo) placar.textContent = '';
}

// ── 10. CORRIGIR SIMULADO ────────────────────────────────────────────────
btnCorrigir.addEventListener('click', () => {
  let acertos = 0;
  let total = Object.keys(respostasCorretas).length;

  Object.entries(respostasCorretas).forEach(([nome, correta]) => {
    const radios = document.querySelectorAll(`input[name="${nome}"]`);
    let respondeu = false;

    radios.forEach((radio) => {
      const item = radio.closest('.opcao-item');
      item.classList.remove('opcao-item--correta', 'opcao-item--errada');

      if (radio.value === correta) {
        item.classList.add('opcao-item--correta');
      }

      if (radio.checked) {
        respondeu = true;
        if (radio.value === correta) {
          acertos++;
        } else {
          item.classList.add('opcao-item--errada');
        }
      }

      radio.disabled = true;
    });
  });

  const pct = total > 0 ? Math.round((acertos / total) * 100) : 0;
  placar.textContent = `Resultado: ${acertos}/${total} (${pct}%) ✔`;
});

// ── 11. NOVA SESSÃO ───────────────────────────────────────────────────────
btnNovaSessao.addEventListener('click', () => {
  // Reset de estado
  arquivosSelecionados = [];
  materiaIdAtual = null;
  respostasCorretas = {};
  dadosResultadoAtual = null;

  // Reset de formulário
  inputMateria.value = '';
  checkLgpd.checked = false;
  selectResumo.value = 'curto';
  selectAtividade.value = 'multipla_escolha';
  inputQtdQuestoes.value = '5';
  renderizarPreview();
  limparStatus();
  btnGerar.disabled = true;

  // Troca de seção
  secaoResultado.hidden = true;
  secaoConfig.hidden = false;
  secaoConfig.scrollIntoView({ behavior: 'smooth' });
  inputMateria.focus();
});

// ── 10. HELPERS DE STATUS ────────────────────────────────────────────────
function mostrarStatus(msg, tipo = 'info') {
  statusMsg.textContent = msg;
  statusMsg.className = `status-msg status-msg--${tipo}`;
}

function limparStatus() {
  statusMsg.textContent = '';
  statusMsg.className = 'status-msg';
}
