# 🗺️ 06-WIREFRAME_IDEAS.md: Arquitetura Visual e Esboços

## 📑 1. Objetivo da Arquitetura

Este documento serve como o "esqueleto" e guia visual para a implementação da interface de usuário. Ele garante a aplicação da **Regra 80/20** (foco no que entrega valor) e do princípio **Data-First**, onde a interface respeita rigorosamente o contrato estabelecido no `SCHEMA.md`.

---

## 📱 2. Wireframe: Tela Principal de Estudos (Mobile-First / Desktop Responsive)
*Foco: Upload simples, configuração rápida e área de leitura imersiva baseada em Glassmorphism.*

**Estrutura da Interface:**
1. **Header Premium:** Título do App com efeito blur transparente e logo minimalista (`backdrop-filter: blur(10px)`).
2. **Card de Upload (A Zona Drop):**
   - Área tracejada para arrastar e soltar arquivos (PDF, DOCX, MP3).
   - Contador visual de arquivos prontos para indexação (ex: "3 arquivos selecionados").
3. **Painel de Ajustes da IA (Dropdowns Rápidos):**
   - Nível do Resumo: [Tópicos, Curto, Completo]
   - Estilo de Atividade: [Múltipla Escolha, Dissertativas, Misto]
4. **Botão de Ação Central:** Botão brilhante, destacado e proeminente: `⚡ Gerar Material de Estudo`.
5. **Result Area (Exibida pós-processamento com transição suave):**
   - Aba 1: 📖 Resumo Estruturado (Markdown Rendered com tipografia limpa).
   - Aba 2: ✍️ Simulado Interativo (Com inputs de resposta e feedback visual instantâneo de erro/acerto).

---

## 🔄 3. Diagrama de Sequência do Processamento
*Detalhamento do fluxo de dados entre a interface e o servidor durante a geração do material.*

```mermaid
sequenceDiagram
    participant J as Interface Web (José)
    participant S as Servidor Python (Ana)
    participant IA as Motor de IA Local/API
    
    J->>S: POST /api/processar (Arquivos + Configurações)
    Note over S: Extrai textos de PDFs/DOCX e metadados de áudio
    S->>IA: Envia prompt estruturado com o contexto consolidado
    IA-->>S: Retorna Resumo + JSON de perguntas
    S->>S: Salva no banco SQLite local (histórico)
    S-->>J: Retorna Status 200 + Dados estruturados de Estudo
    Note over J: Esconde área de upload e exibe área de Resumo e Atividades