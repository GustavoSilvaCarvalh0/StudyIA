# 🧠 StudyAI — Programa de Estudo Orientado por IA

> **O problema real:** você tem PDFs, slides, anotações em DOCX e gravações de aula espalhados por pastas. Estudar deveria ser sobre *entender*, não sobre *garimpar arquivos*. O StudyAI consolida tudo isso em um resumo denso e num simulado pronto para testar você — localmente, sem nenhum dado sair da sua máquina.

---

## ⚡ Funcionalidades do MVP

| Funcionalidade | Status | Detalhe |
| :--- | :--- | :--- |
| **Upload multimídia** | ✅ Operacional | Arrastar e soltar ou clicar — PDF, DOCX, MP3, M4A |
| **Dual-Engine de IA** | ✅ Operacional | Selecionável por sessão: Ollama (offline) ou Gemini / OpenAI GPT-4o Mini (online com chave dinâmica) |
| **Resumo estruturado** | ✅ Operacional | Tópicos / Curto / Completo — cada nível com rigor técnico real, sem bullets vagos |
| **Simulado customizável** | ✅ Operacional | De 1 a 20 questões, múltipla escolha, dissertativas ou misto |
| **Correção imediata** | ✅ Operacional | Feedback visual de acerto/erro com placar ao final |
| **Motor de Exportação** | ✅ Operacional | Download local via Blob: Resumo (.md), Simulado (só perguntas), Gabarito completo |
| **Transcrição de áudio** | 🔜 Próxima sessão | MP3/M4A indexados, transcrição automática pendente |

---

## 🎨 Design e Experiência — Glassmorphism Premium

A interface foi construída pelo **José (Frontend)** com uma única diretriz: zero frameworks de UI.

- **Visual:** Glassmorphism puro — camadas com `backdrop-filter: blur()`, gradientes HSL cuidadosos e sombras de profundidade. Nada de Tailwind, nada de React, nada de CDN externo.
- **Drag & Drop inteligente:** A zona de upload detecta tipo de arquivo, previne duplicatas (RN01 client-side) e exibe preview das tags antes do envio.
- **Painel de IA deslizante:** Configurações de modo (Offline/Online) e chave de API em um painel lateral animado (`transform: translateX`) — sem recarregar a página.
- **Offline-First (RNF03):** Todos os assets (HTML, CSS, JS) são servidos localmente pelo Flask. Nenhuma requisição externa é feita sem escolha explícita do usuário.
- **Latência zero de UI:** Sem bundle step, sem transpilação. O browser carrega `style.css` e `app.js` diretamente da pasta `/static`.

---

## 🗂️ Estrutura de Governança do Projeto

Os arquivos na raiz não são burocracia — são o contrato que impede o projeto de virar código Frankenstein.

| Arquivo | Para que serve |
| :--- | :--- |
| [`01-NORTH_STAR.md`](01-NORTH_STAR.md) | A única frase que define o sucesso do projeto e os limites do que NÃO faremos. Leia antes de qualquer nova sessão. |
| [`02-DERS_MESTRE.md`](02-DERS_MESTRE.md) | O contrato técnico vivo: requisitos de usuário (RU), sistema (RS), funcionais (RF), regras de negócio (RN) e não-funcionais (RNF). |
| [`SCHEMA.md`](SCHEMA.md) | **JSON is Law.** Define as tabelas do SQLite e o contrato exato de API (chaves, tipos, formatos). Frontend e Backend devem espelhar este documento. |
| [`06-WIREFRAME_IDEAS.md`](06-WIREFRAME_IDEAS.md) | O esqueleto visual da interface e o diagrama de sequência do fluxo de dados (Mermaid). |
| [`Vibes/`](Vibes/) | Histórico de VCCs (Vibe-Coding Canvas) — cada sessão de desenvolvimento documentada com escopo, decisões e lições aprendidas. |

---

## 🚀 Execução Rápida

### 1. Instalar dependências

```bash
pip install -r requirements.txt
```

### 2. Escolha seu motor de IA

**Modo Offline — Ollama (recomendado para privacidade total):**

```bash
# Instale o Ollama: https://ollama.com
ollama pull phi3          # modelo leve, ótimo para hardware modesto
# ou
ollama pull llama3:8b     # modelo mais capaz, exige mais RAM
ollama serve              # mantenha rodando em background
```

**Modo Online — Gemini (para hardware lento ou resultados mais precisos):**

Abra o painel ⚙️ na interface, selecione *Online (Gemini/OpenAI)* e cole sua chave.
Chave gratuita em: [aistudio.google.com/apikey](https://aistudio.google.com/apikey)

### 3. Iniciar o servidor

```bash
python app.py
```

Acesse em: **[http://localhost:5000](http://localhost:5000)**

---

## ⚖️ Diretrizes Karpathy de Manutenção

Regras inegociáveis para qualquer futuro giro de código neste projeto:

1. **Regra 80/20** — Entregue 80% do valor com 20% do código. Se a funcionalidade pedida não está no `02-DERS_MESTRE.md`, questione antes de codar.

2. **Mudanças Cirúrgicas** — Altere apenas as linhas necessárias. Não reformate o que funciona. Não mova arquivos sem motivo. Não adicione abstrações onde não há complexidade.

3. **JSON is Law** — O `SCHEMA.md` define as chaves e tipos. Nenhuma rota da Ana pode retornar campos fora do contrato. Nenhum `fetch()` do José pode enviar chaves com nomes diferentes.

4. **Offline-First** — O sistema deve funcionar 100% sem internet. Qualquer dependência de CDN externo é uma violação da RNF03.

5. **Zero ORMs, Zero Frameworks pesados** — SQLite nativo do Python. HTML + CSS + JS Vanilla. A complexidade real do problema não justifica nenhuma abstração além desta pilha.

6. **Documente a sessão** — Ao final de cada VCC, registre o que foi feito, o que funcionou e o que quebrou em `Vibes/`. O próximo agente que entrar no projeto agradece.

---

## 🏗️ Arquitetura em Produção (MVP)

```
StudyAI/
├── app.py              ← Servidor Flask (Ana) — rotas, extração, motor de IA, SQLite
├── requirements.txt    ← 5 dependências. Nem uma a mais.
├── database.db         ← SQLite local (criado automaticamente na primeira execução)
├── uploads/            ← Arquivos recebidos (isolados por materia_id)
└── static/
    ├── index.html      ← Interface única (José)
    ├── style.css       ← Glassmorphism puro — sem CDN
    └── app.js          ← Lógica de UI, fetch, drag-and-drop, exports Blob
```

---

*Construído com o **Vibe Engineering Method (VEM)** — do problema real ao MVP funcional, sem burocracia e sem código Frankenstein.*
