# 📑 Vibe-Coding Canvas (VCC) — Template Oficial

> **Como usar:** Copie este conteúdo para um novo arquivo (ex: `docs/vibes/2026-06-08-sessao-inicial.md`), preencha as seções antes de iniciar o prompt e revise na Seção 10 ao finalizar.

---

## 📅 Identificação da Sessão

- **Projeto:** Plataforma de Estudo Orientada por IA (Resumos e Questionários)[cite: 2]
- **Data:** 08/06/2026
- **Responsável:** Gustavo

---

## 🧠 1. Contexto do Problema

*Qual a dor real e o que já temos em mãos?*

- **A Dor:** Organizar e centralizar múltiplas fontes locais (PDF, DOCX, áudios) para extrair o que é importante para o estudo sem perda de tempo[cite: 1, 2].
- **O que já está pronto:**
  - [x] 01-NORTH_STAR.md (Visão Estratégica)[cite: 8]
  - [x] 02-DERS_MESTRE.md (Requisitos)[cite: 8]
  - [x] SCHEMA.md (Dados - JSON is Law)[cite: 8]
  - [x] 06-WIREFRAME_IDEAS.md (Interface)[cite: 8]
  - **Código Existente:** Nenhum (Início do projeto).
- **Fase do Ciclo de Vida (VEM):**
  - [ ] Fase 0 a 2: Concepção e Requisitos[cite: 8]
  - [ ] Fase 3: Projeto e Arquitetura[cite: 8]
  - [x] Fase 4: Build - Prototype (João)[cite: 8]
  - [x] Fase 5: Build - Productize (Ana)[cite: 8]
  - [ ] Fase 6: Build - Deploy (Piloto)[cite: 8]

---

## 🤖 2. Papel da IA (Persona)

*Qual identidade a IA deve assume nesta sessão?*

- [ ] **Arquiteta:** Desenha estrutura e diagramas Mermaid.[cite: 5]
- [x] **Implementadora (João/Ana):** Escreve código funcional.[cite: 5]
- [ ] **Revisora (Maria):** Audita conformidade e ética.[cite: 5]
- [ ] **Testadora (Tiago):** Gera testes AAA e valida o "Vibe".[cite: 5]

---

## 👤 3. Papel do Humano

*Qual o seu nível de controle sobre a máquina?*

- [x] **Supervisor Ativo:** Revisa cada linha (Nível 9-10).
- [ ] **Validador Final:** Testa apenas o resultado (Nível 1-3).
- **Nível de Supervisão (0-10):** 9
- **Justificativa:** Quero garantir que a IA não adicione complexidade ou bibliotecas pesadas desnecessárias no início[cite: 2, 5].

---

## 🚀 4. Prompt de Abertura (Seed Prompt)

*Cole aqui o prompt inicial exato para configurar a IA (use o PROMPTS.md como base).*
> `Ajam como as personas Ana (Backend) e José (Frontend) sob as diretrizes Karpathy-style. Com base nos arquivos mestre atualizados (01, 02, 06 e SCHEMA), gerem a estrutura de arquivos e o código inicial para o servidor Flask (app.py) com SQLite local, além do index.html e style.css da interface Glassmorphism. O foco é o MVP funcional para upload de arquivos e exibição da interface de estudos.`[cite: 2, 3, 5, 7]

---

## ⚙️ 5. Restrições Técnicas

*As "Hard Rules" da sessão para evitar over-engineering.*

- **Linguagem/Framework:** Python (Flask) no backend e HTML5/CSS3/JS Vanilla no frontend[cite: 2, 3, 5].
- **Bibliotecas Proibidas:** React, Vue, Tailwind, Bootstrap, ORMs pesados (SQLAlchemy)[cite: 2, 3, 5].
- **Tamanho Máximo de Arquivo:** 400 linhas.[cite: 5]
- **Padrões Obrigatórios:** [x] Karpathy Style | [x] Acessibilidade POUR | [x] Offline-First.[cite: 2, 3, 5]

---

## ✅ 6. Critérios de Aceite para o "Vibe"

*O que define o sucesso desta sessão?*

- [x] O servidor Flask inicia localmente sem tracebacks (`python app.py`)[cite: 4, 7].
- [x] O banco `database.db` é inicializado localmente com as tabelas descritas no SCHEMA.md.
- [x] O frontend carrega o estilo Glassmorphism (efeito vidro fosco) e os campos de upload locais funcionando via JavaScript puro[cite: 3, 6].

---

## 🔄 7. Ciclo de Feedback e Rollback

- **Ritmo de Validação:** [x] A cada bloco | [ ] Por arquivo.
- **Estratégia de Rollback (Plano B):**
  - [x] `git revert` ou `git checkout`.
  - [ ] Apagar bloco e pedir correção cirúrgica.[cite: 5]
  - [x] Backup local disponível.

---

## 📦 8. Artefatos Esperados

- **Código:** `app.py`, `index.html`, `style.css`.
- **Documentação:** [x] FINDINGS.md atualizado (caso ocorram erros de inicialização)[cite: 4].

---

## 🛂 9. Checklist de Qualidade Karpathy

- [ ] A IA explicitou suposições antes de codar?[cite: 5]
- [ ] A solução segue a Regra 80/20?[cite: 2, 5]
- [ ] As mudanças foram cirúrgicas (apenas o necessário)?[cite: 5]

---

## 📝 10. Observações Pós-Sessão

*Preencher ao final da interação para alimentar a memória do projeto.*

- **O que funcionou:** (Preencher após os testes)
- **O que falhou:** (Preencher após os testes)
- **Alucinações detectadas:** (Preencher após os testes)
- **Próximo Passo:** Implementar os parsers de texto de arquivos (PDF/DOCX)[cite: 2].

---
*Vibe Engineering Method (VEM) — Do problema ao deploy.*[cite: 8]



